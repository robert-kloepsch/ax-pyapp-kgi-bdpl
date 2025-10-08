import logging
import os
import sys
import time

import pandas as pd
from dotenv import load_dotenv

from tools import (configure_logging, create_apparo_db_engine,
                   log_print_timestep, prettify_df, write_table_to_apparo)

load_dotenv(override=True)
APPARO_DB = os.getenv('APPARO_DB')

logfile = configure_logging('Generate_Keylist')
logger = logging.getLogger(__name__)


def main(mode):
    start_time = time.time()

    # Create engine for BC365 and Apparo DBs
    ap_engine = create_apparo_db_engine()

    log_print_timestep(start_time, "Start loading items of BPT_IMPORT_DBSALES")

    query = f'''
        SELECT [Item_No]
        FROM [{APPARO_DB}].[dbo].[BPT_IMPORT_DBSALES]
        '''
    items = pd.read_sql(query, ap_engine)
    items.drop_duplicates(inplace=True)
    items.reset_index(drop=True, inplace=True)
    items["ITEM_KEY"] = items.index

    log_print_timestep(start_time, f"{len(items)} items loaded from apparo")

    if mode == "test":
        log_print_timestep(start_time, "Test active, writing table only to logfiles")
        logging.debug(prettify_df(items))
    else:
        log_print_timestep(start_time, "Starting upload of table to apparo")
        write_table_to_apparo(items, 'BPT_ITEM_KEY', ap_engine, 'replace')

    log_print_timestep(start_time, "All done")
    return True


if __name__ == "__main__":
    args = sys.argv[1:]
    mode_arg = "test" if "test" in args else False

    try:
        main(mode_arg)
    except Exception as e:
        logging.exception("Fatal error in main loop")
        raise e
