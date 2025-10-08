import logging
import os
import sys
import time

import pandas as pd
from dotenv import load_dotenv

from tools import (configure_logging, create_apparo_db_engine,
                   log_print_timestep, prettify_df, write_table_to_apparo)

logfile = configure_logging('Import_Region_Dimension')
logger = logging.getLogger(__name__)


def main(mode):
    load_dotenv(override=True)
    bpt_working_path = os.getenv("bpt_working_path")
    inputfilepath = os.path.join(bpt_working_path, "data/Dimensionen WSR.xlsx")
    ap_engine = create_apparo_db_engine()
    start_time = time.time()

    rd = pd.read_excel(inputfilepath, sheet_name='Tabelle1')

    # Take the first 16 columns and forward fill them
    rd_filled = rd.iloc[:, :16].ffill(axis=0)
    rd_filled["Top Accounts"] = rd["Top Accounts"]

    if mode == "test":
        log_print_timestep(start_time, "Test active, table written only to logfiles")
        logger.debug(prettify_df(rd_filled))
    else:
        log_print_timestep(start_time, "Starting upload of table to apparo")
        write_table_to_apparo(rd_filled, "TMSD_REGION_DIMENSIONS", ap_engine, behaviour="replace")

    log_print_timestep(start_time, "All done")
    return True


if __name__ == "__main__":
    args = sys.argv[1:]
    mode_arg = "test" if "test" in args else False

    try:
        main(mode_arg)
    except Exception as e:
        logger.exception("Fatal error in main loop")
        raise e
