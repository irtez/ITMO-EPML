"""Unit tests for data loading module."""

import pandas as pd

from src.data.load_data import split_car_name


class TestSplitCarName:
    """Tests for split_car_name function."""

    def test_split_car_name_basic(self) -> None:
        """Test basic car name splitting."""
        df = pd.DataFrame({"CarName": ["toyota corolla", "honda civic"]})
        result = split_car_name(df)

        assert "brand" in result.columns
        assert "model" in result.columns
        assert result["brand"].tolist() == ["toyota", "honda"]

    def test_split_car_name_single_word(self) -> None:
        """Test splitting single word car names."""
        df = pd.DataFrame({"CarName": ["toyota"]})
        result = split_car_name(df)

        assert result["brand"].iloc[0] == "toyota"

    def test_split_car_name_preserves_original(self) -> None:
        """Test that original DataFrame is not modified."""
        df = pd.DataFrame({"CarName": ["toyota corolla"]})
        original_columns = list(df.columns)
        split_car_name(df)

        assert list(df.columns) == original_columns
