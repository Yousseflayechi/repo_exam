import pandas as pd


REQUIRED_COLUMNS = ["age", "salaire", "departement"]


import pandas as pd

def build_dataframe():

    data = {
        "age": [25, 30, 22, 45, 35, 28, 50, 41],
        "salaire": [2800.0, 3200.0, 2100.0, 5000.0, 3800.0, 2600.0, 6200.0, 4500.0],
        "departement": ["IT", "IT", "HR", "Finance", "IT", "HR", "Finance", "IT"]
    }

    df = pd.DataFrame(data)

    # FORCE object type (important for test)
    df["departement"] = df["departement"].astype(object)

    return df


def _check_columns(df):

    missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]

    if missing:
        raise ValueError(f"Missing required columns: {missing}")


def mean_age(df):
    _check_columns(df)
    return df["age"].mean()


def mean_salary(df):
    _check_columns(df)
    return df["salaire"].mean()


def filter_by_department(df, dept):
    _check_columns(df)
    return df[df["departement"] == dept]


def row_count(df):
    _check_columns(df)
    return len(df)




