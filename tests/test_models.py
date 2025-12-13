"""Unit tests for model module."""

import numpy as np
import pytest
from sklearn.linear_model import LinearRegression

from src.models.evaluate import evaluate_model
from src.models.train_model import get_model


class TestGetModel:
    """Tests for get_model function."""

    def test_get_linear_regression(self) -> None:
        """Test getting linear regression model."""
        model = get_model("linear_regression")
        assert isinstance(model, LinearRegression)

    def test_get_random_forest(self) -> None:
        """Test getting random forest model."""
        from sklearn.ensemble import RandomForestRegressor

        model = get_model("random_forest", n_estimators=10)
        assert isinstance(model, RandomForestRegressor)
        assert model.n_estimators == 10

    def test_unknown_model_raises_error(self) -> None:
        """Test that unknown model name raises ValueError."""
        with pytest.raises(ValueError, match="Unknown model"):
            get_model("unknown_model")


class TestEvaluateModel:
    """Tests for evaluate_model function."""

    def test_evaluate_model_metrics(self) -> None:
        """Test that evaluation returns expected metrics."""
        # Create simple model and data
        X = np.array([[1], [2], [3], [4], [5]])
        y = np.array([2, 4, 6, 8, 10])

        model = LinearRegression()
        model.fit(X, y)

        metrics = evaluate_model(model, X, y)

        assert "r2_score" in metrics
        assert "mae" in metrics
        assert "mse" in metrics
        assert "rmse" in metrics
        assert metrics["r2_score"] == pytest.approx(1.0, rel=1e-5)
