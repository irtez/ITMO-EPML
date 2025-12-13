"""Main training script."""

from pathlib import Path

import typer
from loguru import logger

from src.config.settings import settings
from src.data.load_data import load_car_price_data
from src.data.preprocessing import (
    create_train_test_split,
    preprocess_features,
    scale_features,
)
from src.features.build_features import (
    create_engine_features,
    create_fuel_efficiency_features,
    create_size_features,
)
from src.models.evaluate import evaluate_model, print_metrics
from src.models.train_model import get_model, save_model
from src.utils.logging import setup_logging

app = typer.Typer()


@app.command()
def main(
    model_name: str = typer.Option(
        "random_forest",
        "--model",
        "-m",
        help="Model to train",
    ),
    data_path: Path = typer.Option(
        None,
        "--data",
        "-d",
        help="Path to data file",
    ),
    output_path: Path = typer.Option(
        Path("models"),
        "--output",
        "-o",
        help="Output directory for model",
    ),
) -> None:
    """Train a car price prediction model."""
    setup_logging(log_level="INFO")

    # Load data
    df = load_car_price_data(data_path)
    logger.info(f"Loaded dataset with shape: {df.shape}")

    # Feature engineering
    df = create_engine_features(df)
    df = create_size_features(df)
    df = create_fuel_efficiency_features(df)

    # Preprocessing
    features, target = preprocess_features(df)
    X_train, X_test, y_train, y_test = create_train_test_split(features, target)

    # Scale features
    X_train_scaled, X_test_scaled, scaler = scale_features(X_train, X_test)

    # Train model
    model_kwargs = {}
    if model_name not in ["linear_regression"]:
        model_kwargs["random_state"] = settings.model.random_state
    model = get_model(model_name, **model_kwargs)
    logger.info(f"Training {model_name}...")
    model.fit(X_train_scaled, y_train)

    # Evaluate
    metrics = evaluate_model(model, X_test_scaled, y_test)
    print_metrics(metrics)

    # Save model
    save_model(
        model,
        output_path / f"{model_name}.joblib",
        metadata={
            "model_name": model_name,
            "metrics": metrics,
            "feature_columns": list(features.columns),
        },
    )

    logger.success(f"Training complete! Model saved to {output_path}")


if __name__ == "__main__":
    app()
