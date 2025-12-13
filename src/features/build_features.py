"""Feature engineering for car price prediction."""

import pandas as pd


def create_engine_features(df: pd.DataFrame) -> pd.DataFrame:
    """Create engine-related features.

    Args:
        df: Input DataFrame.

    Returns:
        DataFrame with new engine features.
    """
    df = df.copy()

    # Engine power to weight ratio
    if "horsepower" in df.columns and "curbweight" in df.columns:
        df["power_to_weight"] = df["horsepower"] / df["curbweight"]

    # Compression per cylinder
    if "compressionratio" in df.columns and "cylindernumber" in df.columns:
        # Map cylinder names to numbers
        cylinder_map = {
            "two": 2,
            "three": 3,
            "four": 4,
            "five": 5,
            "six": 6,
            "eight": 8,
            "twelve": 12,
        }
        if df["cylindernumber"].dtype == object:
            df["num_cylinders"] = df["cylindernumber"].map(cylinder_map)
        else:
            df["num_cylinders"] = df["cylindernumber"]

    return df


def create_size_features(df: pd.DataFrame) -> pd.DataFrame:
    """Create size-related features.

    Args:
        df: Input DataFrame.

    Returns:
        DataFrame with new size features.
    """
    df = df.copy()

    # Car volume approximation
    if all(col in df.columns for col in ["carlength", "carwidth", "carheight"]):
        df["car_volume"] = df["carlength"] * df["carwidth"] * df["carheight"]

    # Length to width ratio
    if "carlength" in df.columns and "carwidth" in df.columns:
        df["length_width_ratio"] = df["carlength"] / df["carwidth"]

    return df


def create_fuel_efficiency_features(df: pd.DataFrame) -> pd.DataFrame:
    """Create fuel efficiency features.

    Args:
        df: Input DataFrame.

    Returns:
        DataFrame with fuel efficiency features.
    """
    df = df.copy()

    # Average MPG
    if "citympg" in df.columns and "highwaympg" in df.columns:
        df["avg_mpg"] = (df["citympg"] + df["highwaympg"]) / 2
        df["mpg_diff"] = df["highwaympg"] - df["citympg"]

    return df
