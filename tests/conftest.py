"""Pytest configuration and fixtures."""

from collections.abc import Generator
from pathlib import Path

import pandas as pd
import pytest


@pytest.fixture
def sample_car_data() -> pd.DataFrame:
    """Create sample car data for testing."""
    return pd.DataFrame(
        {
            "car_ID": [1, 2, 3],
            "CarName": ["toyota corolla", "honda civic", "ford focus"],
            "fueltype": ["gas", "gas", "diesel"],
            "aspiration": ["std", "turbo", "std"],
            "carbody": ["sedan", "hatchback", "sedan"],
            "horsepower": [100, 120, 110],
            "curbweight": [2500, 2300, 2600],
            "citympg": [25, 28, 22],
            "highwaympg": [32, 35, 30],
            "price": [15000, 18000, 16000],
        }
    )


@pytest.fixture
def temp_model_dir(tmp_path: Path) -> Generator[Path, None, None]:
    """Create temporary directory for model storage."""
    model_dir = tmp_path / "models"
    model_dir.mkdir()
    yield model_dir


@pytest.fixture
def sample_features() -> pd.DataFrame:
    """Create sample features for testing."""
    return pd.DataFrame(
        {
            "feature1": [1.0, 2.0, 3.0, 4.0, 5.0],
            "feature2": [0.5, 1.0, 1.5, 2.0, 2.5],
            "feature3": [10, 20, 30, 40, 50],
        }
    )
