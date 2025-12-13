"""Configuration settings using Pydantic."""

from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class DataConfig(BaseSettings):
    """Data-related configuration."""

    raw_data_path: Path = Field(
        default=Path("data/CarPrice_Assignment.csv"),
        description="Path to raw data file",
    )
    processed_data_path: Path = Field(
        default=Path("data/processed"),
        description="Path to processed data directory",
    )
    test_size: float = Field(default=0.2, ge=0.0, le=1.0)
    random_state: int = Field(default=42)


class ModelConfig(BaseSettings):
    """Model-related configuration."""

    model_name: str = Field(default="random_forest")
    model_path: Path = Field(default=Path("models"))
    n_estimators: int = Field(default=100, ge=1)
    max_depth: int | None = Field(default=None)
    random_state: int = Field(default=42)


class TrainingConfig(BaseSettings):
    """Training-related configuration."""

    experiment_name: str = Field(default="car_price_prediction")
    cv_folds: int = Field(default=5, ge=2)
    scoring_metrics: list[str] = Field(
        default=["r2", "neg_mean_squared_error", "neg_mean_absolute_error"]
    )


class Settings(BaseSettings):
    """Main settings class combining all configurations."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_nested_delimiter="__",
        extra="ignore",
    )

    project_name: str = Field(default="Car Price Prediction")
    debug: bool = Field(default=False)

    data: DataConfig = Field(default_factory=DataConfig)
    model: ModelConfig = Field(default_factory=ModelConfig)
    training: TrainingConfig = Field(default_factory=TrainingConfig)


# Global settings instance
settings = Settings()
