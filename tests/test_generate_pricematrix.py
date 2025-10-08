from datetime import datetime

import numpy as np
import pandas as pd
import pytest

from generate_pricematrix import (load_exchangerates, load_saleprices,
                                  load_salescode_currency_key, lookup_prices,
                                  main)


@pytest.fixture(scope='module')
def fxd_saleprices(fxd_bc_engine):
    return load_saleprices(fxd_bc_engine)


@pytest.fixture(scope='module')
def fxd_mockupprices():
    cols = ['Item No_', 'Customer Price Group', 'Starting Date', 'Ending Date', 'Unit Price', 'timestamp']
    prices = [
        ['A2.0501', '22', '2000-01-01 00:00:00.000', '2014-07-31 00:00:00.000', 17.700, 0x00000060019E5EEE],
        ['A2.0501', '22', '2014-08-01 00:00:00.000', '2015-12-31 00:00:00.000', 18.750, 0x00000060019E5EF3],
        ['A2.0501', '22', '2016-01-01 00:00:00.000', '2017-01-31 00:00:00.000', 18.450, 0x00000060019E5EF8],
        ['A2.0501', '22', '2017-02-01 00:00:00.000', '2019-01-31 00:00:00.000', 19.110, 0x00000060019E5EFD],
        ['A2.0501', '22', '2019-02-01 00:00:00.000', '2020-06-30 00:00:00.000', 19.659, 0x00000060019E5F03],
        ['A2.0501', '22', '2020-07-01 00:00:00.000', '2020-12-31 00:00:00.000', 20.502, 0x00000060019E5F08],
        ['A2.0501', '22', '2021-01-01 00:00:00.000', '2021-03-31 00:00:00.000', 21.342, 0x00000060019E5F0D],
        ['A2.0501', '22', '2021-04-01 00:00:00.000', '2099-01-01 00:00:00.000', 22.410, 0x00000060019E5F12],
        ['A2.9009', '22', '2016-01-01 00:00:00.000', '2099-01-01 00:00:00.000', 18.450, 0x00000060019E638A],
        ['A9.1750', '22', '2014-10-13 00:00:00.000', '2015-12-31 00:00:00.000', 34.706, 0x00000060019E7D58],
        ['A9.1750', '22', '2016-01-01 00:00:00.000', '2017-01-31 00:00:00.000', 32.286, 0x00000060019E7D5D],
        ['A9.1750', '22', '2017-02-01 00:00:00.000', '2019-01-31 00:00:00.000', 33.417, 0x00000060019E7D62],
        ['A9.1750', '22', '2019-02-01 00:00:00.000', '2020-06-30 00:00:00.000', 34.374, 0x00000060019E7D67],
        ['A9.1750', '22', '2020-07-01 00:00:00.000', '2020-12-31 00:00:00.000', 35.847, 0x00000060019E7D6C],
        ['A9.1750', '22', '2021-01-01 00:00:00.000', '2022-07-27 00:00:00.000', 37.321, 0x0000006032B4E52D],
        ['T3.0202', '22', '2019-02-01 00:00:00.000', '2020-06-30 00:00:00.000', 14.376, 0x00000060019EC410],
        ['T3.0202', '22', '2020-07-01 00:00:00.000', '2020-12-31 00:00:00.000', 14.992, 0x00000060019EC415],
        ['T3.0202', '22', '2021-01-01 00:00:00.000', '2099-01-01 00:00:00.000', 15.607, 0x00000060019EC41A],
        ['T3.9006', '22', '2019-02-01 00:00:00.000', '2022-11-30 00:00:00.000', 14.376, 0x000000603DCF2362],
        ['A2.0384', '22', '2021-10-01 00:00:00.000', '2099-01-01 00:00:00.000', 17.927, 0x0000006006045473],
        ['A9.1750', '22', '2022-11-22 00:00:00.000', '2099-01-01 00:00:00.000', 40.194, 0x000000603DCF275D],
        ['V7.4306', '26', '2016-01-01 00:00:00.000', '2017-02-28 00:00:00.000', 68.096, 0x00000060019ECCE2],
        ['V7.4306', '26', '2017-03-01 00:00:00.000', '2022-10-31 00:00:00.000', 68.912, 0x000000603DC07E05],
        ['V7.4306', '26', '2022-11-01 00:00:00.000', '2099-01-01 00:00:00.000', 74.769, 0x000000603DC07E14]
    ]

    prices_df = pd.DataFrame(prices, columns=cols)
    prices_df = prices_df.astype({"Starting Date": 'datetime64[ns]', "Ending Date": 'datetime64[ns]', 'timestamp': np.object_})
    prices_df.replace(datetime(1753, 1, 1), None, inplace=True)

    return prices_df


@pytest.fixture
def fxd_exchangerates(fxd_ap_engine):
    return load_exchangerates(fxd_ap_engine)


@pytest.fixture
def fxd_salescode_currency_key(fxd_bc_engine):
    return load_salescode_currency_key(fxd_bc_engine)


# --- Load Saleprices -------------------------------------

def test_load_saleprices(fxd_saleprices):
    assert type(fxd_saleprices) is pd.DataFrame
    assert len(fxd_saleprices) > 0


def test_mockupprice_types(fxd_mockupprices):
    target_dtypes = {
        'Item No_': np.object_,
        'Customer Price Group': np.object_,
        'Starting Date': np.datetime64,
        'Ending Date': np.datetime64,
        'Unit Price': np.float64,
        'timestamp': np.object_
    }
    prices_dtypes = {col: dtype.type for col, dtype in fxd_mockupprices.dtypes.to_dict().items()}
    assert prices_dtypes == target_dtypes


def test_saleprice_types_with_live_data(fxd_saleprices):
    target_dtypes = {
        'Item No_': np.object_,
        'Customer Price Group': np.object_,
        'Starting Date': np.datetime64,
        'Ending Date': np.datetime64,
        'Unit Price': np.float64,
        'timestamp': np.object_
    }
    prices_dtypes = {col: dtype.type for col, dtype in fxd_saleprices.dtypes.to_dict().items()}
    assert prices_dtypes == target_dtypes


# --- Load exchangerates and salescode --------------------

def test_load_exchangerates(fxd_exchangerates):
    assert type(fxd_exchangerates) is pd.DataFrame
    assert len(fxd_exchangerates) > 0


def test_salescode_currency_key(fxd_salescode_currency_key):
    assert type(fxd_salescode_currency_key) is dict
    assert len(fxd_salescode_currency_key) > 0


# --- Lookup prices ---------------------------------------

def test_lookup_prices_amount(fxd_mockupprices):
    item, salescode, year = "A2.0501", "22", 2022
    prices = lookup_prices(item, salescode, year, fxd_mockupprices)
    assert type(prices) is tuple
    assert len(prices) == 14


def test_lookup_prices_values_with_mockup_1(fxd_mockupprices):
    item, salescode, year = "A2.0501", "22", 2022
    prices = lookup_prices(item, salescode, year, fxd_mockupprices)
    start_date = pd.Timestamp(datetime(2021, 4, 1))
    end_date = pd.Timestamp(datetime(2099, 1, 1))
    assert prices == (
        22.410, 22.410, 22.410, 22.410, 22.410, 22.410, 22.410,
        22.410, 22.410, 22.410, 22.410, 22.410, start_date, end_date
    )


def test_lookup_prices_values_with_mockup_2(fxd_mockupprices):
    item, salescode, year = "V7.4306", "26", 2022
    prices = lookup_prices(item, salescode, year, fxd_mockupprices)
    start_date = pd.Timestamp(datetime(2022, 11, 1))
    end_date = pd.Timestamp(datetime(2099, 1, 1))
    assert prices == (
        68.912, 68.912, 68.912, 68.912, 68.912, 68.912, 68.912,
        68.912, 68.912, 68.912, 74.769, 74.769, start_date, end_date
    )


def test_lookup_prices_values_with_exchange_rates(fxd_mockupprices):
    item, salescode, year = "A2.0501", "22", 2022
    exchange_rates = [1, 1, 1, 0.75, 0.75, 0.75, 1.25, 1.25, 1.25, 0.9, 0.9, 0.9]
    prices = lookup_prices(item, salescode, year, fxd_mockupprices, exchange_rates)
    start_date = pd.Timestamp(datetime(2021, 4, 1))
    end_date = pd.Timestamp(datetime(2099, 1, 1))
    assert prices == (
        22.410, 22.410, 22.410, 16.8075, 16.8075, 16.8075, 28.0125,
        28.0125, 28.0125, 20.169, 20.169, 20.169, start_date, end_date
    )


def test_lookup_prices_values_with_live(fxd_saleprices):
    item, salescode, year = "V7.4306", "26", 2022
    prices = lookup_prices(item, salescode, year, fxd_saleprices)
    start_date = pd.Timestamp(datetime(2022, 11, 1))
    end_date = pd.Timestamp(datetime(2024, 7, 31))
    assert prices == (
        68.912, 68.912, 68.912, 68.912, 68.912, 68.912, 68.912, 68.912,
        68.912, 68.912, 74.7696, 74.7696, start_date, end_date
    )


def test_integration_of_pricematrix():
    assert main('test')
