import pytest
import pandas as pd

from src.df_ops import (
    build_dataframe,
    mean_age,
    mean_salary,
    filter_by_department,
    row_count
)


@pytest.fixture
def df():
    return build_dataframe()


def test_dataframe_structure(df):

    assert list(df.columns) == ["age", "salaire", "departement"]

    assert len(df) == 8

    assert df["age"].dtype == "int64"
    assert df["salaire"].dtype == "float64"
    assert df["departement"].dtype == "object"


def test_mean_age(df):

    assert mean_age(df) == pytest.approx(34.5)


def test_mean_salary(df):

    assert mean_salary(df) == pytest.approx(3775.0)


def test_filter_by_department(df):

    df_it = filter_by_department(df, "IT")

    assert len(df_it) == 4

    assert all(df_it["departement"] == "IT")


def test_row_count(df):

    assert row_count(df) == 8
