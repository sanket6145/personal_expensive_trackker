
import pandas as pd


def convert_to_dataframe(data):

    columns = [
        "id",
        "title",
        "amount",
        "category",
        "date",
        "description"
    ]

    df = pd.DataFrame(data, columns=columns)

    if not df.empty:
        df["date"] = pd.to_datetime(df["date"])
        df["amount"] = pd.to_numeric(df["amount"])

    return df


def get_total_expense(df):

    if df.empty:
        return 0

    return df["amount"].sum()


def get_average_expense(df):

    if df.empty:
        return 0

    return df["amount"].mean()


def get_category_analysis(df):

    if df.empty:
        return pd.Series(dtype="float64")

    return df.groupby("category")["amount"].sum().sort_values(
        ascending=False
    )


def get_monthly_analysis(df):

    if df.empty:
        return pd.Series(dtype="float64")

    monthly = df.copy()

    monthly["month"] = monthly["date"].dt.to_period("M").astype(str)

    return monthly.groupby("month")["amount"].sum()


def get_highest_expense(df):

    if df.empty:
        return None

    return df.loc[df["amount"].idxmax()]


def get_highest_category(df):

    if df.empty:
        return None

    category_data = get_category_analysis(df)

    return category_data.idxmax()
