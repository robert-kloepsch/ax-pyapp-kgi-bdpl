import logging
import logging.config
import os
import platform
import sys
import time
from datetime import datetime

import pandas as pd
import pkg_resources
from dotenv import load_dotenv
from sqlalchemy import create_engine

load_dotenv(override=True)


def create_apparo_db_engine():
    ''' Connect a database engine to the apparo SQL server '''
    apparo_server = os.getenv("APPARO_SERVER")
    appro_user = os.getenv("APPARO_USER")
    apparo_password = os.getenv("APPARO_PASSWORD")
    apparo_db = os.getenv("APPARO_DB")

    conn_string = f"mssql+pyodbc://{appro_user}:{apparo_password}@{apparo_server}/{apparo_db}?driver=SQL+Server"
    engine = create_engine(conn_string)

    logging.info(f'Created apparo db connection to {apparo_db}.')
    return engine


def create_bc_db_engine():
    ''' Connect a database engine to the Navision SQL server '''
    bc_server = os.getenv("BC_SERVER")
    bc_user = os.getenv("BC_USER")
    bc_password = os.getenv("BC_PASSWORD")
    bc_db = os.getenv("BC_DB")

    if platform.system() == 'Windows':
        engine = create_engine(f"mssql+pyodbc://{bc_user}:{bc_password}@{bc_server}/{bc_db}?driver=SQL+Server")
    else:
        # This requires server settings to be stored in /usr/local/etc/odbc.ini
        if bc_db == 'BC-LIVE':
            engine = create_engine(f"mssql+pyodbc://{bc_user}:{bc_password}@MSSQL_DSN_BC_LIVE")
        elif bc_db == 'BC-TEST':
            engine = create_engine(f"mssql+pyodbc://{bc_user}:{bc_password}@MSSQL_DSN_BC_TEST")
    return engine


def load_budget_year(ap_engine):
    ''' Load [Currency Exchange Rate$437] and return most recent exchange values for currencies'''
    apparo_db = os.getenv("APPARO_DB")
    query = f'''
            SELECT [Year]
            FROM [{apparo_db}].[dbo].[BPT_BUD_TEMPLATE_PM]
            '''
    year_df = pd.read_sql(query, ap_engine)
    return year_df.iloc[0, 0]


def write_table_to_apparo(frame: pd.DataFrame, tablename: str, ap_engine, behaviour='replace', dtype=None):
    """ Write Dataframe as aparo table according to specified behaviour. """
    frame.to_sql(name=tablename, con=ap_engine, schema='dbo', if_exists=behaviour, index=False, dtype=dtype)


def delete_all_entries_of_apparo_table(tablename: str, ap_engine):
    """Remove all entries of an apparo table"""
    with ap_engine.connect() as con:
        con.execute(f"DELETE FROM {tablename}")


def prettify_title(title: str) -> str:
    return '\n' + '-'*40 + '\n' + title + '\n' + '-'*40


def prettify_df(df: pd.DataFrame, name="", n=100) -> str:
    """Takes a df as input and returns it as prettified string with title and number of rows"""

    count_desc = str(len(df))

    if len(df) > n:
        count_desc = str(n) + " of " + str(len(df))
        df = df.head(n)

    pretty_df_str = "Printing Dataframe: "
    pretty_df_str += name
    pretty_df_str += '\n\t' + df.round(2).to_string().replace('\n', '\n\t')
    pretty_df_str += "\n\n\tShowing " + count_desc + " entries."

    dtypes_string = '  -  ' + ', '.join([str(col) + ": " + str(df[col].dtype) for col in df.columns])
    pretty_df_str += dtypes_string + '\n'

    return pretty_df_str


def configure_logging(file_prefix: str):
    if 'pytest' in sys.modules:
        logger = logging.getLogger(__name__)
        logger.debug('Pytest running, therefore not creating own logfile')
        return

    now = datetime.now()

    logs_path = os.getenv("bpt_logging_path")
    if logs_path is None:
        raise ValueError("Environment variable 'bpt_logging_path' does not exist")
    else:
        logs_path = str(logs_path)

    working_path = os.getenv("bpt_working_path")
    if working_path is None:
        raise ValueError("Environment variable 'bpt_working_path' does not exist")
    else:
        working_path = str(working_path)
    logging_config_file = os.path.join(working_path, "logging.conf")

    file_name = file_prefix + "_" + now.strftime('%Y_%m_%d_%H%M%S') + '.log'
    file_path = os.path.join(logs_path, file_name)

    logging.config.fileConfig(logging_config_file, defaults={'logfilename': file_path})
    return file_path


def log_print_title(text: str):
    text = "\n" + "-"*40 + "\n" + str.upper(text)
    logging.info(text)
    print(text)


def log_print_timestep(start_time, text=""):
    runtime = round(time.time() - start_time, 2)
    logline = "\n" + text+"\nRuntime since start: %s seconds" % runtime
    logging.info(logline)
    print(logline)


def string_packages_formatted() -> str:
    """Loads all installed packages and returns a string with
    with the packages in 4 evenly formatted columns

    Returns
    -------
    str
        4 columns with packages/versions
    """
    def tab_list(ls):
        width = len(max(ls, key=len)) - 5
        t_ls = []
        for p in ls:
            name, version = p.split(" ")
            name = name + (width-len(name))*" "
            version = version + (8-len(version))*" "
            t_ls.append(name+version)
        return t_ls

    def split_list(ls):
        width = len(max(ls, key=len))
        mid_index = len(ls)//2
        col_a = ls[:mid_index]
        col_b = ls[mid_index:]
        s_ls = []
        for i in range(len(col_b)):
            if i == len(col_a):
                s_ls.append(col_b[i] + (width-len(col_b[i]))*" ")
            else:
                s_ls.append(col_a[i] + "       " + col_b[i])

        return s_ls

    pl = pkg_resources.working_set
    ls = [p.project_name + " " + p.version for p in pl]

    ls = tab_list(ls)
    ls = split_list(ls)
    ls = split_list(ls)

    s = ""
    for ll in ls:
        s += ll + "\n"
    return s
