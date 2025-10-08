"""
Script to provide a matrix for exchange rate of foreign currencies.
Source is the BC table [Currency Exchange Rate$437] and the rates are stored
in a per month format in the Apparo table BPT_EXCHANGEMATRIX
"""
import sys
import datetime
import logging
import sqlalchemy as sqa
import pandas as pd
from tools import prettify_df, configure_logging
from tools import create_apparo_db_engine, create_bc_db_engine
from tools import load_budget_year, write_table_to_apparo

logfile = configure_logging('Exchange_Matrix')
logger = logging.getLogger(__name__)

pd.options.display.max_columns = 100


def lookup_rates(currency: str, year: int, exchange_df: pd.DataFrame) -> list:
    "Finds the correct exchange rate of a specific currency for each month in a given year"

    rates = []

    currency_filter = exchange_df["Currency Code"] == currency
    lookup_df = exchange_df[currency_filter]
    lookup_list = lookup_df[["Starting Date", "Final Exch_ Amount"]].values.tolist()
    lookup_list.sort(key=lambda row: row[0], reverse=True)

    for month in range(1, 13):
        first_of_month = datetime.datetime(year, month, 1)
        rate = 1

        for idx, lookup_entry in enumerate(lookup_list):
            (entry_start, entry_rate) = lookup_entry

            is_last_rate = idx+1 == len(lookup_list)

            # Comparison to NaT always returs False
            is_valid = entry_start <= first_of_month

            if is_last_rate:
                rate = entry_rate
                break
            if is_valid:
                rate = entry_rate
                break

        rates.append(rate)
    return rates


def load_exchangerates(bc_engine: sqa.engine.Engine) -> pd.DataFrame:
    ''' Load [Currency Exchange Rate$437] and return most recent exchange values for currencies'''
    query = '''
            SELECT [Currency Code], [Starting Date], [Exchange Rate Amount], [Relational Exch_ Rate Amount]
            FROM [BC-LIVE].[dbo].[Kägi Söhne AG$Currency Exchange Rate$437dbf0e-84ff-417a-965d-ed2bb9650972]
            '''
    curr_ex_df = pd.read_sql(query, bc_engine)
    exchange_df = curr_ex_df[["Currency Code", "Starting Date", "Exchange Rate Amount", "Relational Exch_ Rate Amount"]]
    exchange_df["Final Exch_ Amount"] = exchange_df["Relational Exch_ Rate Amount"] / exchange_df["Exchange Rate Amount"]
    return exchange_df


def main(mode):
    """Main procedure function of the generate exchange matrix script"""

    # Create engines for BC365 DB
    bc_engine = create_bc_db_engine()
    ap_engine = create_apparo_db_engine()
    year = int(load_budget_year(ap_engine))

    exchange_df = load_exchangerates(bc_engine)
    logger.info("Exchange rates loaded")

    all_years = [year-1, year, year+1]
    curr_list = exchange_df["Currency Code"].unique().tolist()

    exchange_matrix = []
    logger.info(f"Generating exchangematrix for {str(year)}")
    for year in all_years:
        year_matrix = []
        for currency in curr_list:
            monthly_rates = lookup_rates(currency, year, exchange_df)
            monthly_rates.insert(0, currency)
            monthly_rates.insert(0, year)
            year_matrix.append(monthly_rates)

        exchange_matrix = exchange_matrix + year_matrix

    columns = ["Year", "Currency Code", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12"]
    exchange_matrix_df = pd.DataFrame(exchange_matrix, columns=columns)
    logger.info("Exchange matrix created")

    if mode == "test":
        logger.info("Test active, writing exchange matrix only to logfile")
        logger.debug(prettify_df(exchange_matrix_df, "Exchange matrix"))
    else:
        logger.info("Writing exchange matrix to aparo...")
        write_table_to_apparo(exchange_matrix_df, 'BPT_EXCHANGEMATRIX', ap_engine, 'replace')
        logger.info("Exchange matrix written back to Aparo")

    # Calculate how many entries didn't find an exchange rate
    value_counts = exchange_matrix_df.loc[:, '1':'12'].sum(axis=1).value_counts()
    if 12 in value_counts.index:
        empty_count = value_counts.loc[12]
    else:
        empty_count = 0
    percentage = round((empty_count/len(exchange_matrix_df))*100, 2)

    logger.info(f"Exchange matrix finished. Empty: {str(empty_count)} ({str(percentage)}%)")
    return True


if __name__ == "__main__":
    args = sys.argv[1:]
    mode_arg = "test" if "test" in args else False

    try:
        main(mode_arg)
    except Exception as e:
        logging.exception("Fatal error in main loop")
        raise e
