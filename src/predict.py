"""Prediction script."""

from pathlib import Path

import pandas as pd
import typer
from loguru import logger

from src.models.train_model import load_model
from src.utils.logging import setup_logging

app = typer.Typer()


@app.command()
def main(
    model_path: Path = typer.Argument(..., help="Path to trained model"),
    input_data: Path = typer.Option(
        None,
        "--input",
        "-i",
        help="Path to input data CSV",
    ),
) -> None:
    """Make predictions using a trained model."""
    setup_logging(log_level="INFO")

    # Load model
    model, metadata = load_model(model_path)
    logger.info(f"Loaded model: {metadata.get('model_name', 'unknown')}")

    if input_data:
        # Load input data
        df = pd.read_csv(input_data)

        # Get feature columns from metadata
        feature_cols = metadata.get("feature_columns", [])
        if feature_cols:
            df = df[feature_cols]

        # Make predictions
        predictions = model.predict(df)

        # Output predictions
        for i, pred in enumerate(predictions):
            print(f"Sample {i + 1}: ${pred:,.2f}")
    else:
        logger.warning("No input data provided. Use --input to specify data file.")


def predict_single(
    model_path: Path,
    features: dict[str, float],
) -> float:
    """Make a single prediction.

    Args:
        model_path: Path to trained model.
        features: Dictionary of feature names to values.

    Returns:
        Predicted price.
    """
    model, metadata = load_model(model_path)
    feature_cols = metadata.get("feature_columns", list(features.keys()))

    df = pd.DataFrame([features])[feature_cols]
    prediction: float = float(model.predict(df)[0])

    return prediction


if __name__ == "__main__":
    app()
