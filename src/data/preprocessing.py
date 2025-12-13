"""Data preprocessing utilities."""

from typing import Tuple

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler


def preprocess_features(
    df: pd.DataFrame,
    target_column: str = "price",
) -> Tuple[pd.DataFrame, pd.Series]:
    """Preprocess features for model training.

    Args:
        df: Input DataFrame with raw features.
        target_column: Name of the target column.

    Returns:
        Tuple of (features DataFrame, target Series).
    """
    df = df.copy()

    # Separate target
    target = df[target_column]
    features = df.drop(columns=[target_column, "car_ID", "CarName"], errors="ignore")

    # Encode categorical variables
    categorical_cols = features.select_dtypes(include=["object"]).columns
    for col in categorical_cols:
        le = LabelEncoder()
        features[col] = le.fit_transform(features[col].astype(str))

    return features, target


def create_train_test_split(
    features: pd.DataFrame,
    target: pd.Series,
    test_size: float = 0.2,
    random_state: int = 42,
) -> Tuple[pd.DataFrame, pd.DataFrame, pd.Series, pd.Series]:
    """Create train/test split.

    Args:
        features: Feature DataFrame.
        target: Target Series.
        test_size: Proportion of test set.
        random_state: Random seed for reproducibility.

    Returns:
        Tuple of (X_train, X_test, y_train, y_test).
    """
    return train_test_split(
        features,
        target,
        test_size=test_size,
        random_state=random_state,
    )


def scale_features(
    X_train: pd.DataFrame,
    X_test: pd.DataFrame,
) -> Tuple[np.ndarray, np.ndarray, StandardScaler]:
    """Scale features using StandardScaler.

    Args:
        X_train: Training features.
        X_test: Test features.

    Returns:
        Tuple of (scaled X_train, scaled X_test, fitted scaler).
    """
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    return X_train_scaled, X_test_scaled, scaler
