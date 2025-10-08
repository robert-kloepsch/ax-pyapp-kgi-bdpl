import logging
import os
import sys

import pandas as pd
from dotenv import load_dotenv

from tools import (configure_logging, create_apparo_db_engine, prettify_df,
                   write_table_to_apparo)

load_dotenv(override=True)

logfile = configure_logging('Import_TMSD_DBSales')
logger = logging.getLogger(__name__)


def main(mode):
    bpt_working_path = os.getenv("bpt_working_path")
    inputfilepath = os.path.join(bpt_working_path, "data/TMSD_BUDGET_TEMPLATE.csv")
    ap_engine = create_apparo_db_engine()

    # Load dbsales.csv
    tmsd_dbsales = pd.read_csv(inputfilepath, delimiter=",")
    scope = ["ACT", "BUD", "FC"]
    tmsd_dbsales[scope] = tmsd_dbsales[scope].apply(lambda x: x.str.replace(",", ".")).astype("float64").round(2)

    if mode == "test":
        logger.info("Test active, table written only to logfiles")
        logger.debug(prettify_df(tmsd_dbsales))
    else:
        logger.info("Starting upload of table to apparo")
        write_table_to_apparo(tmsd_dbsales, 'TMSD_IMPORT_DBSALES', ap_engine, 'replace')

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
