from datetime import datetime
from functools import partial

import pandas as pd
import pytest

from write_exceldebitors import (calculate_discounts, load_article_csv,
                                 load_customer_df, main)


@pytest.fixture(scope='module')
def fxd_mockupdiscounts():
    cols = ['Debitor', 'Discount Description', 'Discount _', 'Discount Level', 'Start Date', 'End Date']
    data = [
        [302279, 'Skonto',                2.50,  2,  '1753-01-01 00:00:00.000',  '1753-01-01 00:00:00.000'],
        [302279, 'Rechnungsrabatt',      14.00,  1,  '2019-02-01 00:00:00.000',  '2019-12-31 00:00:00.000'],
        [302279, 'Rechnungsrabatt',      13.00,  1,  '1753-01-01 00:00:00.000',  '2019-01-30 00:00:00.000'],
        [302279, 'Rechnungsrabatt',      14.40,  1,  '2020-01-01 00:00:00.000',  '2022-05-31 00:00:00.000'],
        [302279, 'EZHG-Rabatt',           3.00,  3,  '1753-01-01 00:00:00.000',  '1753-01-01 00:00:00.000'],
        [302279, 'Rechnungsrabatt',      15.10,  1,  '2022-06-01 00:00:00.000',  '1753-01-01 00:00:00.000'],
        [302279, 'Lagerrabatt',           5.10,  1,  '2022-01-01 00:00:00.000',  '1753-01-01 00:00:00.000'],
        [737943, 'Zentrallager-Rabatt',   6.00,  1,  '1753-01-01 00:00:00.000',  '2021-12-31 00:00:00.000'],
        [737943, 'Lagerrabatt',           4.88,  1,  '2022-01-01 00:00:00.000',  '1753-01-01 00:00:00.000'],
        [737943, 'Artikelrabatt',        18.52,  1,  '2022-01-01 00:00:00.000',  '1753-01-01 00:00:00.000'],
        [698889, 'Basisrabatt',          17.00,  1,  '1753-01-01 00:00:00.000',  '1753-01-01 00:00:00.000']
    ]
    discounts_df = pd.DataFrame(data, columns=cols)
    discounts_df = discounts_df.astype({"Start Date": 'datetime64[ns]', "End Date": 'datetime64[ns]'})
    discounts_df['End Date'] = discounts_df['End Date'].replace(datetime(1753, 1, 1), datetime(2099, 1, 1))
    return discounts_df


@pytest.fixture(scope='module')
def fxd_mockup_debitors_before_discount():
    cols = ['KRG', 'Name', 'Debitor', 'Startdatum', 'Enddatum', 'Customer Price Group', 'Item No_',
            'JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC',
            'Current_Price_Start_Date', 'Current_Price_End_Date']
    data = [
        ['EU01', 'Edeka Südwest', 302279, '2014-01-01', None, '7K',  'A1.0080', 10.65, 10.65, 10.65, 10.65, 10.65, 10.65, 10.65, 10.65, 10.65, 10.65, 10.65, 10.65, '2018-12-18', None],  # noqa: E501
        ['EU01', 'Edeka Südwest', 302279, '2014-01-01', None, '7K',  'A1.0104', 37.29, 37.29, 37.29, 37.29, 37.29, 37.29, 37.29, 37.29, 37.29, 37.29, 37.29, 37.29, '2019-11-15', None],  # noqa: E501
        ['EU01', 'Edeka Südwest', 302279, '2014-01-01', None, '7K',  'A1.3080', 10.65, 10.65, 10.65, 10.65, 10.65, 10.65, 10.65, 10.65, 10.65, 10.65, 10.65, 10.65, '2018-01-01', None],  # noqa: E501
        ['EU11', 'Rewe Süd',      737943, '2014-01-01', None, '7K',  'A1.0080', 10.65, 10.65, 10.65, 10.65, 10.65, 10.65, 10.65, 10.65, 10.65, 10.65, 10.65, 10.65, '2018-12-18', None],  # noqa: E501
        ['EU11', 'Rewe Süd',      737943, '2014-01-01', None, '7K',  'A1.0104', 37.29, 37.29, 37.29, 37.29, 37.29, 37.29, 37.29, 37.29, 37.29, 37.29, 37.29, 37.29, '2019-11-15', None],  # noqa: E501
        ['EU11', 'Rewe Süd',      737943, '2014-01-01', None, '7K',  'A1.3080', 10.65, 10.65, 10.65, 10.65, 10.65, 10.65, 10.65, 10.65, 10.65, 10.65, 10.65, 10.65, '2018-01-01', None],  # noqa: E501
        ['CH05', "Otto's",        698889, '2014-01-01', None, '13O', 'A1.3081', 13.63, 13.63, 13.63, 13.63, 13.63, 13.63, 13.63, 13.63, 13.63, 13.63, 13.63, 13.63, '2022-11-01', None]  # noqa: E501
    ]
    debitors_df = pd.DataFrame(data, columns=cols)
    debitors_df = debitors_df.astype({
        "Startdatum": 'datetime64[ns]', "Enddatum": 'datetime64[ns]',
        "Current_Price_Start_Date": 'datetime64[ns]', "Current_Price_End_Date": 'datetime64[ns]'
    })
    return debitors_df


@pytest.fixture()
def fxd_empty_article_csv(tmp_path):
    file_path = tmp_path / 'artcile.xlsx'
    empty_df = pd.DataFrame(columns=['KRG', 'Name', 'Debitor', 'Artikel', 'Startdatum', 'Enddatum', 'VK-Preis'])
    empty_df.to_csv(file_path)
    return file_path


@pytest.fixture()
def fxd_small_article_csv(tmp_path):
    file_path = tmp_path / 'artcile.xlsx'
    small_df = pd.DataFrame(
        data={'KRG':        ['AS16', 'AS16', 'ZZ80', 'ZZ80', 'ZZ80', 'ZZ80', 'ZZ80', 'ZZ80', 'ZZ80', 'ZZ80'],
              'Name':       ['7-Eleven', '7-Eleven', 'Travel Retail RoW', 'Travel Retail RoW', 'Travel Retail RoW', 'Travel Retail RoW', 'Travel Retail RoW', 'Travel Retail RoW', 'Travel Retail RoW', 'Travel Retail RoW'],  # noqa: E501
              'Debitor':    ['461249', '461249', '461468', '461468', '461468', '461468', '461468', '461468', '461468', '461468'],
              'Artikel':    ['A1.3013', 'B2.0320', 'A4.3723', 'P1.0000', 'P2.0000', 'V7.4216', 'X2.0402', 'X9.0707', 'Y4.3723', 'Y5.3811'],
              'Startdatum': ['01.01.2023', '01.01.2023', '24.04.2023', '24.04.2023', '24.04.2023', '24.04.2023', '24.04.2023', '24.04.2023', '24.04.2023', '24.04.2023'],  # noqa: E501
              'Enddatum':   [None, None, None, None, None, None, None, None, None, None],
              'VK-Preis':   [23, 21, 47.4, 35.84, 35.84, 52.4, 83.79, 48.6, 47.4, 46.5]}
    )
    small_df.to_csv(file_path, sep=";", encoding="ISO-8859-1", index=False)

    return file_path


def test_calculate_discounts(fxd_mockup_debitors_before_discount, fxd_mockupdiscounts):
    year = 2022
    partial_function = partial(calculate_discounts, year=year, discounts_df=fxd_mockupdiscounts)
    discounts_df = fxd_mockup_debitors_before_discount.apply(partial_function, axis=1)

    # Expected calculation:           Price    Level 1                  Level 2           Level 3
    assert discounts_df.iloc[0, 7] == 10.65 * (100 - 14.4 - 5.1)/100 * (100 - 2.5)/100 * (100 - 3)/100  # Result: 8.1081511875
    assert discounts_df.iloc[0, 12] == 10.65 * (100 - 15.1 - 5.1)/100 * (100 - 2.5)/100 * (100 - 3)/100  # Result: 8.037645525

    # Expected calculation:           Price    All discounts on the same level
    assert discounts_df.iloc[4, 7] == 37.29 * (100 - (18.52 + 4.88))/100  # Result: 26.326739999999997

    assert discounts_df.iloc[6, 7] == 13.63 * (100 - 17.0)/100  # Result: 11.3129


def test_integration_of_write_exceldebitors():
    assert main('test')


def test_small_csv_is_loadable(fxd_small_article_csv, fxd_bc_engine):
    customer_price_group = load_customer_df(fxd_bc_engine)
    input_df = load_article_csv(customer_price_group, fxd_small_article_csv)
    assert input_df is not None
    assert len(input_df) > 0
    required_columns = [
        "Item No_", "Customer Price Group",
        "JAN", "FEB", "MAR", "APR",
        "MAY", "JUN", "JUL", "AUG",
        "SEP", "OCT", "NOV", "DEC",
        "Current_Price_Start_Date",
        "Current_Price_End_Date",
        "P_D365", "P_XLS"
    ]
    assert all([column in required_columns for column in input_df.columns])
