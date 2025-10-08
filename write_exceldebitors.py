"""Write Excel Debitors

Script to load the debitors.csv provided by Kägi into the apparo database.
The path to the excel file is specified in the .env file in the root folder.
The name of the apparo target tabel is dbo.BPT_EXCELDEBITORS.
"""

import logging
import os
import sys
from datetime import datetime
from functools import partial

import pandas as pd
import sqlalchemy
from dotenv import load_dotenv

from tools import (configure_logging, create_apparo_db_engine,
                   create_bc_db_engine, load_budget_year, prettify_df,
                   write_table_to_apparo)

load_dotenv(override=True)
APPARO_DB = os.getenv('APPARO_DB')

logfile = configure_logging('Write_Exceldebitors')
logger = logging.getLogger(__name__)


def load_customer_df(bc_engine) -> pd.DataFrame:
    '''Load [Debitor] and [Customer Price Group] as customer_df'''
    query = '''
            SELECT [No_] as [Debitor], [Customer Price Group]
            FROM [BC-LIVE].[dbo].[Kägi Söhne AG$Customer$437dbf0e-84ff-417a-965d-ed2bb9650972]
            '''
    customer_df = pd.read_sql(query, bc_engine)
    customer_df['Debitor'] = pd.to_numeric(customer_df['Debitor'], errors='coerce')
    return customer_df


def load_article_csv(customer_price_groups: pd.DataFrame, injected_csv_path: str = None) -> pd.DataFrame:
    types = {'KRG': str,
             'Name': str,
             'Debitor': int,
             'Artikel': str,
             'Startdatum': str,
             'Enddatum': str,
             'VK-Preis': float}

    # Loading and cleaning
    if injected_csv_path is None:
        articles_file = os.getenv("bpt_article_file")
    else:
        articles_file = injected_csv_path

    articles_df = pd.read_csv(articles_file, delimiter=";", encoding="ISO-8859-1", dtype=types, parse_dates=['Startdatum', 'Enddatum'])

    logger.debug(prettify_df(articles_df, 'Raw loaded article.csv'))

    # Transformation
    articles_df.dropna(how='all', inplace=True)
    articles_df.rename(columns={
        "Artikel": "Item No_", "Startdatum": "Current_Price_Start_Date",
        "Enddatum": "Current_Price_End_Date"
    }, inplace=True)
    articles_df['Current_Price_Start_Date'] = pd.to_datetime(articles_df['Current_Price_Start_Date'], format='%d.%m.%Y').fillna('1753-01-01 00:00:00.000')  # noqa: E501
    articles_df['Current_Price_End_Date'] = pd.to_datetime(articles_df['Current_Price_End_Date'], format='%d.%m.%Y').fillna('2099-01-01 00:00:00.000')  # noqa: E501

    month_columns = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
    for month in month_columns:
        articles_df[month] = articles_df['VK-Preis']

    articles_df['P_D365'] = ''
    articles_df['P_XLS'] = 'x'

    # Adding customer price group
    articles_df = pd.merge(articles_df, customer_price_groups, how='left', on='Debitor')

    # Selection
    article_columns = ["Item No_", "Customer Price Group"]
    price_info_columns = ["Current_Price_Start_Date", "Current_Price_End_Date", "P_D365", "P_XLS"]
    articles_df = articles_df[article_columns + month_columns + price_info_columns]

    logger.debug(prettify_df(articles_df, 'Finalised article.csv'))
    return articles_df


def load_units_with_weight(bc_engine) -> list:
    '''Load [Item Unit of Measure$437] as unit_of_measure_df'''
    query = '''
        SELECT DISTINCT [Item No_]
        FROM [BC-LIVE].[dbo].[Kägi Söhne AG$Item Unit of Measure$437dbf0e-84ff-417a-965d-ed2bb9650972]
        WHERE [Weight] > 0
        '''
    df = pd.read_sql(query, bc_engine)
    return df['Item No_'].to_list()


def load_pricematrix_df(ap_engine) -> pd.DataFrame:
    '''Load [BPT_PRICEMATRIX] as pricematrix_df'''
    query = f'''
        SELECT *
        FROM [{APPARO_DB}].[dbo].[BPT_PRICEMATRIX]
        '''
    pricematrix_df = pd.read_sql(query, ap_engine)
    return pricematrix_df


def load_discounts_df(bc_engine: sqlalchemy.engine.Engine, year: int) -> pd.DataFrame:
    """
    Load [Kägi Söhne AG$Customer DiscountASC] and return sale prices as a Dataframe with [Debitor],
    [Discount Description], [Discount _], [Discount Level], [Start Date], [End Date] and [Not applicable for Qlik]"""

    query = '''
            SELECT
                [Customer No_] as Debitor ,[Discount Description] ,[Discount _] ,
                [Discount Level] ,[Start Date] ,[End Date], [Not applicable for Qlik]
            FROM [BC-LIVE].[dbo].[Kägi Söhne AG$Customer DiscountASC$2f9f65f9-01ba-4b8b-9cc4-13c7aa8e61a7]
            WHERE [Not applicable for Qlik] = 0
            '''

    discounts = pd.read_sql(query, bc_engine)
    discounts['End Date'] = discounts['End Date'].replace(datetime(1753, 1, 1), datetime(2099, 1, 1))
    discounts = discounts[discounts['End Date'].dt.year >= year]
    discounts['Debitor'] = pd.to_numeric(discounts['Debitor'], 'coerce')

    return discounts


def calculate_discounts(row: pd.Series, year: int, discounts_df: pd.DataFrame) -> pd.Series:
    """Function to be applied on a dataframe via .apply(). Calculates the discounts for every month in a row"""

    nr_discount_levels = 3
    month_list = ['JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC']
    row_values = row.to_dict()

    # Apply discounts according to their level
    try:
        for level in range(1, nr_discount_levels + 1):  # Go through level 1 to 3

            customer_filter = (discounts_df['Debitor'] == row_values['Debitor'])
            level_filter = (discounts_df['Discount Level']) == level
            partially_filtered_discounts_df = discounts_df[customer_filter & level_filter]

            if len(partially_filtered_discounts_df) == 0:
                continue

            for idx, month in enumerate(month_list):
                month_nr = idx+1
                price_date = datetime(year, month_nr, 1)

                month_filter = (discounts_df['Start Date'] <= price_date) & (discounts_df['End Date'] >= price_date)
                fully_filtered_discounts_df = discounts_df[customer_filter & level_filter & month_filter]

                # Discounts on the same level can be applied as sum
                percentage_sum = fully_filtered_discounts_df['Discount _'].sum()
                row_values[month] = row_values[month] * (100 - percentage_sum)/100

    except Exception as e:
        logger.exception("Fatal error in discount calculation loop")
        raise e

    return pd.Series(row_values)


def main(mode):
    ap_engine = create_apparo_db_engine()
    bc_engine = create_bc_db_engine()
    year = int(load_budget_year(ap_engine))

    bpt_debitor_file = os.getenv("bpt_debitor_file")

    logger.info("Loading debitors.csv from: " + bpt_debitor_file)
    debitor_df = pd.read_csv(bpt_debitor_file, delimiter=";", encoding="ISO-8859-1")
    debitor_df = debitor_df.astype({'Startdatum': 'datetime64[ns]', 'Enddatum': 'datetime64[ns]'})

    # Loading customer price groups
    customer_df = load_customer_df(bc_engine)
    debitor_df = pd.merge(debitor_df, customer_df, how='left', on="Debitor")
    logger.info("Debitors merged with customer price group from BC")
    logger.debug(prettify_df(debitor_df, "Debitors with CPG"))

    # Loading prices and articles.csv and filtering them
    pricematrix_df = load_pricematrix_df(ap_engine)
    articles_df = load_article_csv(customer_df)
    units_with_weight = load_units_with_weight(bc_engine)
    articles_df = articles_df[articles_df['Item No_'].isin(units_with_weight)]
    logger.debug(prettify_df(articles_df, "Articles after filtering for weight"))

    # Concatinate prices not already in the price matrix
    pm_key = list(zip(pricematrix_df['Item No_'], pricematrix_df['Customer Price Group']))

    temp_df = articles_df.copy()
    temp_df['art_key'] = list(zip(temp_df['Item No_'], temp_df['Customer Price Group']))
    in_pricematrix_filter = temp_df['art_key'].map(lambda x: x in pm_key)

    logger.debug(f"{temp_df['art_key']=}")
    logger.debug(f"{in_pricematrix_filter=}")
    logger.debug(f"{articles_df=}")

    not_in_pricematrix = articles_df[~in_pricematrix_filter]
    logger.debug(f"{not_in_pricematrix=}")

    logger.debug(in_pricematrix_filter)
    logger.debug(prettify_df(not_in_pricematrix, "Adding following prices from article.csv, as they are not in the pricematrix"))

    all_prices = pd.concat([pricematrix_df, not_in_pricematrix], axis=0)
    logger.info("Generated all prices from pricematrix and article.csv")
    logger.debug(prettify_df(all_prices, "All prices"))

    # Mergind prices with debitors
    debitor_df = pd.merge(debitor_df, all_prices, how='left', on="Customer Price Group")
    logger.info("Debitors merged with prices from price matrix")
    logger.debug(prettify_df(debitor_df, "Debitors with prices"))

    # Loading discounts
    discounts_df = load_discounts_df(bc_engine, year)
    logger.info(f'Discounts loaded for year {year}')
    logger.debug(prettify_df(discounts_df, 'Discounts'))

    # Calculating discounts
    partial_function = partial(calculate_discounts, year=year, discounts_df=discounts_df)
    logger.info("Running discount calculation...")
    debitor_df = debitor_df.apply(partial_function, axis=1)
    logger.debug(prettify_df(debitor_df, "Debitor with discounts"))

    if mode == "test":
        logger.info("Test active, table written only to logfiles")
        logger.debug(prettify_df(debitor_df, 'Exceldebitors', n=200))
    else:
        logger.info("Starting upload of table to apparo")
        sqa_types = {'Startdatum': sqlalchemy.Date, 'Enddatum': sqlalchemy.Date,
                     'Current_Price_Start_Date': sqlalchemy.Date, 'Current_Price_End_Date': sqlalchemy.Date}
        write_table_to_apparo(debitor_df, 'BPT_EXCELDEBITORS', ap_engine, 'replace', dtype=sqa_types)

    logger.info("All done")
    return True


if __name__ == "__main__":
    args = sys.argv[1:]
    mode_arg = "test" if "test" in args else False

    try:
        main(mode_arg)
    except Exception as e:
        logger.exception("Fatal error in main loop")
        raise e
