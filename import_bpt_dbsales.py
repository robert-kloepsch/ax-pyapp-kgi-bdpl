"""
Script to provide a matrix for exchange rate of foreign currencies.
Source is the BC table [Currency Exchange Rate$437] and the rates are stored
in a per month format in the Apparo table BPT_EXCHANGEMATRIX
"""
import logging
import os
import sys

import pandas as pd
from dotenv import load_dotenv

from tools import (configure_logging, create_apparo_db_engine, prettify_df,
                   write_table_to_apparo)

logfile = configure_logging('Import_BPT_DBSales')
logger = logging.getLogger(__name__)

load_dotenv(override=True)


def main(mode):
    bpt_working_path = os.getenv("bpt_working_path")
    inputfilepath = os.path.join(bpt_working_path, "data/BPT_BUDGET_TEMPLATE.csv")
    ap_engine = create_apparo_db_engine()

    # Load dbsales.csv
    budget_template_df = pd.read_csv(inputfilepath, delimiter=",")

    replace_dict = {
        "Jan": 1, "Feb": 2,  "Mrz": 3,  "Apr": 4,
        "Mai": 5, "Jun": 6,  "Jul": 7,  "Aug": 8,
        "Sep": 9, "Okt": 10, "Nov": 11, "Dez": 12
    }

    budget_template_df["Month"] = budget_template_df["Month"].replace(replace_dict)

    if mode == "test":
        logger.info("Test active, table written only to logfiles")
        logger.debug(prettify_df(budget_template_df))
    else:
        logger.info("Starting upload of table to apparo")
        write_table_to_apparo(budget_template_df, 'BPT_IMPORT_DBSALES', ap_engine, 'replace')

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
