from datetime import datetime
from collections import Counter
import pandas as pd

from tracker import get_history


def get_dataframe():
    """
    Convert history into a pandas DataFrame.
    """

    history = get_history()

    if not history:
        return pd.DataFrame(
            columns=[
                "timestamp",
                "price",
                "brand",
                "date",
                "month",
                "weekday"
            ]
        )

    df = pd.DataFrame(history)

    df["timestamp"] = pd.to_datetime(df["timestamp"])

    df["date"] = df["timestamp"].dt.date

    df["month"] = df["timestamp"].dt.strftime("%B %Y")

    df["weekday"] = df["timestamp"].dt.day_name()

    return df


def daily_counts():
    """
    Cigarettes smoked each day.
    """

    df = get_dataframe()

    if df.empty:
        return pd.DataFrame(columns=["date", "count"])

    return (
        df.groupby("date")
        .size()
        .reset_index(name="count")
    )


def monthly_spending():
    """
    Money spent each month.
    """

    df = get_dataframe()

    if df.empty:
        return pd.DataFrame(columns=["month", "spent"])

    return (
        df.groupby("month")["price"]
        .sum()
        .reset_index(name="spent")
    )


def monthly_counts():
    """
    Cigarettes smoked each month.
    """

    df = get_dataframe()

    if df.empty:
        return pd.DataFrame(columns=["month", "count"])

    return (
        df.groupby("month")
        .size()
        .reset_index(name="count")
    )


def brand_statistics():
    """
    Statistics grouped by brand.
    """

    df = get_dataframe()

    if df.empty:
        return pd.DataFrame(
            columns=[
                "brand",
                "count",
                "spent"
            ]
        )

    return (
        df.groupby("brand")
        .agg(
            count=("brand", "count"),
            spent=("price", "sum")
        )
        .reset_index()
        .sort_values(
            by="count",
            ascending=False
        )
    )


def weekday_statistics():
    """
    Cigarettes smoked by weekday.
    """

    df = get_dataframe()

    if df.empty:
        return pd.DataFrame(
            columns=[
                "weekday",
                "count"
            ]
        )

    order = [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
        "Sunday"
    ]

    result = (
        df.groupby("weekday")
        .size()
        .reindex(order, fill_value=0)
        .reset_index(name="count")
    )

    return result