"""
Script to provide a price matrix that is then further used by the budget
planungs tool process. Sources are various tables from the BC ERP System
and the values are written to a apparo table named dbo.BPT_PRICEMATRIX
"""

import logging
import os
import sys
from datetime import datetime

import numpy as np
import pandas as pd
import sqlalchemy
from dotenv import load_dotenv

from tools import (configure_logging, create_apparo_db_engine,
                   create_bc_db_engine, load_budget_year, prettify_df,
                   write_table_to_apparo)

load_dotenv(override=True)
APPARO_DB = os.getenv('APPARO_DB')

logfile = configure_logging('Generate_Pricematrix')
logger = logging.getLogger(__name__)

pd.options.display.max_columns = 100
pd.options.display.max_rows = 100
pd.options.display.width = 1000


def lookup_prices(item: str, salescode: str, year: int, saleprices_df: pd.DataFrame, currency_rates=None) -> tuple:
    """
    Returns single row of the pricematrix for a specific combination of item and salescode

    Parameters
    ----------
    item : str
        Item to look up e.a. 'A2.348'
    salescode : str
        Salescode to look up e.a. "13"
    year : int
        Year to consider when checking prices
    salesprice_df : pd.DataFrame
        Prices to use as a lookup table
    discounts_df : pd.DataFrame
        Multilevel discounts that are applied to the prices
    currency_rate : List[float], optional
        Currency rate to use if it is foreign

    Returns
    -------
    tuple
        Tuple with 12 prices needed for a row in the price matrix
        as well as the start and end date of the most current price
    """

    prices = []
    has_multiple_prices = False
    has_missing_price = False

    item_filter = saleprices_df["Item No_"].values == item
    sales_code_filter = saleprices_df["Customer Price Group"].values == salescode
    lookup_df = saleprices_df[item_filter & sales_code_filter]

    current_price_start_date = None
    current_price_end_date = None

    for month in range(1, 13):
        date = np.datetime64(datetime(year, month, 1))  # casting to np values for performance
        start_filter = lookup_df["Starting Date"].values <= date
        end_filter = lookup_df["Ending Date"].values >= date
        price_df = lookup_df[start_filter & end_filter]

        if len(price_df) == 0:
            has_missing_price = True
            month_price = 0
        else:
            recent_price_info = price_df.iloc[-1]
            month_price = recent_price_info["Unit Price"]
            current_price_start_date = recent_price_info["Starting Date"]
            current_price_end_date = recent_price_info["Ending Date"]
            if len(price_df) > 1:
                has_multiple_prices = True

        if currency_rates is not None:
            month_price = month_price * currency_rates[month-1]

        prices.append(month_price)

    result_tuple = (*prices, current_price_start_date, current_price_end_date)

    if has_missing_price:
        ...
        # Commented logging out as it is expected and for performance reasons
        # logger.warning(f"At least one price is missing for the combination: {item=} and {salescode=} {year=}")
    if has_multiple_prices:
        logger.warning(f"Multiple prices applicable for combination: {item=} and {salescode=} for {year=}")

    return result_tuple


def load_saleprices(bc_engine) -> pd.DataFrame:
    """
    Load [Kägi Söhne AG$Sales Price$437] and return sale prices as a Dataframe with
    [Item No_], [Customer Price Group], [Starting Date], [Ending Date], [Unit Price], [timestamp]"""

    query = '''
            SELECT [Item No_], [Sales Code] as [Customer Price Group], [Starting Date], [Ending Date], [Unit Price], [timestamp]
            FROM [BC-LIVE].[dbo].[Kägi Söhne AG$Sales Price$437dbf0e-84ff-417a-965d-ed2bb9650972]
            '''
    salesprice_df = pd.read_sql(query, bc_engine)
    salesprice_df.loc[salesprice_df['Starting Date'] == '1753-01-01 00:00:00.000', 'Starting Date'] = '2000-01-01 00:00:00.000'
    salesprice_df.loc[salesprice_df['Ending Date'] == '1753-01-01 00:00:00.000', 'Ending Date'] = '2099-01-01 00:00:00.000'
    return salesprice_df


def load_exchangerates(ap_engine: sqlalchemy.engine.Engine) -> pd.DataFrame:
    """Load [BPT_EXCHANGEMATRIX] and return it with year and currency as its multilevel index."""

    query = f'''
            SELECT [Year], [Currency Code], [1], [2], [3], [4], [5], [6], [7], [8], [9], [10], [11], [12]
            FROM [{APPARO_DB}].[dbo].[BPT_EXCHANGEMATRIX]
            '''
    exchange_df = pd.read_sql(query, ap_engine)
    exchange_df.set_index(['Year', 'Currency Code'], inplace=True)
    return exchange_df


def load_salescode_currency_key(bc_engine) -> dict:
    """Load [Customer$437] as dictionary"""

    query = '''
    SELECT [Customer Price Group] as CPG, [Currency Code]
    FROM [BC-LIVE].[dbo].[Kägi Söhne AG$Customer$437dbf0e-84ff-417a-965d-ed2bb9650972]
    '''
    sc_key_df = pd.read_sql(query, bc_engine)
    sc_key_df.replace("", pd.NA, inplace=True)
    sc_key_df.drop_duplicates("CPG", inplace=True)
    sc_key_df.dropna(inplace=True)
    sc_key_df.set_index("CPG", inplace=True)
    sc_key_dict = sc_key_df.to_dict()["Currency Code"]
    return sc_key_dict


def main(mode) -> bool:
    """
    Generates prices for all existing combinations loaded from BC in form of
    a matrix having an entry for every month of a specified year
    """

    logging.info("Starting script")

    # Create engine for BC365 DB
    bc_engine = create_bc_db_engine()
    ap_engine = create_apparo_db_engine()
    year = int(load_budget_year(ap_engine))

    saleprices_df = load_saleprices(bc_engine)
    logger.info("Saleprices loaded")
    logger.debug(prettify_df(saleprices_df, "Salesprices"))

    combinations_ls = saleprices_df[["Customer Price Group", "Item No_"]].drop_duplicates().values.tolist()

    logger.info("Combinations loaded")

    exchange_df = load_exchangerates(ap_engine)
    logger.info("Exchangerates loaded")
    logger.debug(prettify_df(exchange_df, "Exchangerates"))

    sc_key_dict = load_salescode_currency_key(bc_engine)
    logger.info("Salescode-To-Currency-Key loaded")
    logger.debug(sc_key_dict)

    pricematrix_list = []
    logger.info("Generating pricematrix for " + str(year))
    for group, item in combinations_ls:
        if group in sc_key_dict:
            currency = sc_key_dict[group]
            ex_rates = exchange_df.loc[(year, currency)]
            prices = lookup_prices(item, group, year, saleprices_df, ex_rates)
        else:
            prices = lookup_prices(item, group, year, saleprices_df)

        # adding item and group information
        prices = (item, group, *prices)
        pricematrix_list.append(prices)

    comb_columns = ["Item No_", "Customer Price Group"]
    month_columns = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
    price_date_columns = ["Current_Price_Start_Date", "Current_Price_End_Date"]
    all_columns = comb_columns + month_columns + price_date_columns
    pricematrix_df = pd.DataFrame(pricematrix_list, columns=all_columns)
    pricematrix_df['Current_Price_Start_Date'] = pd.to_datetime(pricematrix_df['Current_Price_Start_Date']).dt.date
    pricematrix_df['Current_Price_End_Date'] = pd.to_datetime(pricematrix_df['Current_Price_End_Date']).dt.date
    pricematrix_df['P_D365'] = 'x'
    pricematrix_df['P_XLS'] = ''

    logger.info("Pricematrix created")
    logger.debug(prettify_df(pricematrix_df[pricematrix_df["Customer Price Group"].str.contains("9O")]))

    if mode == "test":
        logger.info("Test active, writing pricematrix only to logfile")
    else:
        logger.info("Writing pricematrix to aparo...")
        write_table_to_apparo(pricematrix_df, 'BPT_PRICEMATRIX', ap_engine, 'replace')
        logger.info("Writing done")

    month_cells = pricematrix_df.loc[:, month_columns]
    empty_count = month_cells.sum(axis=1).value_counts().loc[0.0]
    percentage = round((empty_count/len(pricematrix_df))*100, 2)

    logger.debug(prettify_df(pricematrix_df.sample(n=100), "Sample of final pricematrix"))

    logger.info(f"Pricematrix finished with {len(pricematrix_df)} entries. Empty: {str(empty_count)} ({str(percentage)}%)")
    return True


if __name__ == "__main__":
    args = sys.argv[1:]
    mode_arg = "test" if "test" in args else False

    try:
        main(mode_arg)
    except Exception as e:
        logger.exception("Fatal error in main loop")
        raise e
