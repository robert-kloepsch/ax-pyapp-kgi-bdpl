import pytest
import pandas as pd
import sqlalchemy as sqa

from generate_exchange_matrix import load_exchangerates, lookup_rates, main


@pytest.fixture
def fxd_exchangerates(fxd_bc_engine: sqa.engine.Engine) -> pd.DataFrame:
    return load_exchangerates(fxd_bc_engine)


def test_load_exchangerates_dimensions(fxd_exchangerates):
    assert len(fxd_exchangerates) > 0
    assert len(fxd_exchangerates.columns) == 5


def test_lookup_currency_dimensions(fxd_exchangerates):
    monthly_exchange_rates = lookup_rates("CHF", 2021, fxd_exchangerates)
    assert len(monthly_exchange_rates) == 12


def test_integration_of_exchange_matrix():
    assert main('test')
