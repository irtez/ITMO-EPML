"""Data loading utilities for the Car Price Prediction project."""

from pathlib import Path
from typing import Optional

import pandas as pd
from loguru import logger


def load_car_price_data(
    data_path: Optional[Path] = None,
    encoding: str = "utf-8",
) -> pd.DataFrame:
    """Load car price dataset from CSV file.

    Args:
        data_path: Path to the CSV file. If None, uses default path.
        encoding: File encoding. Defaults to "utf-8".

    Returns:
        DataFrame with car price data.

    Raises:
        FileNotFoundError: If the data file is not found.
        pd.errors.EmptyDataError: If the file is empty.
    """
    if data_path is None:
        data_path = Path(__file__).parent.parent.parent / "data" / "CarPrice_Assignment.csv"

    logger.info(f"Loading data from {data_path}")

    if not data_path.exists():
        raise FileNotFoundError(f"Data file not found: {data_path}")

    df = pd.read_csv(data_path, encoding=encoding)
    logger.info(f"Loaded {len(df)} records with {len(df.columns)} columns")

    return df


def split_car_name(df: pd.DataFrame) -> pd.DataFrame:
    """Split CarName column into brand and model.

    Args:
        df: DataFrame with CarName column.

    Returns:
        DataFrame with additional 'brand' and 'model' columns.
    """
    df = df.copy()
    df["brand"] = df["CarName"].str.split(" ").str[0].str.lower()
    df["model"] = df["CarName"].str.split(" ", n=1).str[1]
    return df
