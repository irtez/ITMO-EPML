# Makefile for ML Project automation

.PHONY: help install format lint test clean docker-build docker-run train

# Default target
help:
	@echo "Available commands:"
	@echo "  make install      - Install dependencies with Poetry"
	@echo "  make format       - Format code with Black and isort"
	@echo "  make lint         - Run all linters"
	@echo "  make test         - Run tests with pytest"
	@echo "  make clean        - Remove build artifacts"
	@echo "  make docker-build - Build Docker image"
	@echo "  make docker-run   - Run training in Docker"
	@echo "  make train        - Train the model locally"
	@echo "  make pre-commit   - Run pre-commit on all files"

# Installation
install:
	poetry install
	poetry run pre-commit install

# Formatting
format:
	poetry run black src tests
	poetry run isort src tests

# Linting
lint:
	poetry run ruff check src tests
	poetry run mypy src
	poetry run bandit -r src -c pyproject.toml

# Testing
test:
	poetry run pytest -v --cov=src --cov-report=term-missing

test-fast:
	poetry run pytest -v -m "not slow"

# Cleaning
clean:
	rm -rf __pycache__ .pytest_cache .mypy_cache .ruff_cache
	rm -rf dist build *.egg-info
	rm -rf htmlcov .coverage coverage.xml
	rm -rf outputs/* logs/*
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete

# Docker
docker-build:
	docker build -t car-price-prediction .

docker-run:
	docker run -v $(PWD)/models:/app/models car-price-prediction

# Training
train:
	poetry run python -m src.train --model random_forest

train-all:
	poetry run python -m src.train --model linear_regression
	poetry run python -m src.train --model ridge
	poetry run python -m src.train --model random_forest
	poetry run python -m src.train --model gradient_boosting

# Pre-commit
pre-commit:
	poetry run pre-commit run --all-files

# Update dependencies
update:
	poetry update
	poetry run pre-commit autoupdate
