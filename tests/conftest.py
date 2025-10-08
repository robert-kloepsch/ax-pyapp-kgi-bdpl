import pytest
from tools import create_apparo_db_engine, create_bc_db_engine


@pytest.fixture(scope='session')
def fxd_ap_engine():
    return create_apparo_db_engine()


@pytest.fixture(scope='session')
def fxd_bc_engine():
    return create_bc_db_engine()
