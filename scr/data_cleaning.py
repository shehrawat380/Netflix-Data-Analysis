"""
src/data_cleaning.py
Basic cleaning utilities for the Netflix dataset.
"""

import pandas as pd
from typing import Optional

def basic_clean(df: pd.DataFrame) -> pd.DataFrame:
    """
    Perform basic cleaning:
      - drop duplicates
      - parse date_added
      - strip whitespace from object columns
    """
    df = df.copy()
    df = df.drop_duplicates().reset_index(drop=True)

    # parse date_added if present
    if "date_added" in df.columns:
        df["date_added"] = pd.to_datetime(df["date_added"], errors="coerce")

    # strip whitespace for object columns (preserve NaN)
    for col in df.select_dtypes(include=["object"]).columns:
        df[col] = df[col].where(df[col].isna(), df[col].astype(str).str.strip())

    return df

def fill_missing_country(df: pd.DataFrame, default: Optional[str] = "Not Given") -> pd.DataFrame:
    """
    Fill missing or empty country values with a default string.
    """
    df = df.copy()
    if "country" in df.columns:
        df["country"] = df["country"].replace({"": None})
        df["country"] = df["country"].fillna(default)
    return df
