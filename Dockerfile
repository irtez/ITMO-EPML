# Multi-stage Dockerfile for Car Price Prediction ML Project
# Stage 1: Builder
FROM python:3.10-slim as builder

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install Poetry
ENV POETRY_VERSION=1.7.1
ENV POETRY_HOME=/opt/poetry
ENV POETRY_VENV=/opt/poetry-venv
ENV POETRY_CACHE_DIR=/opt/.cache

RUN python -m venv $POETRY_VENV \
    && $POETRY_VENV/bin/pip install -U pip setuptools \
    && $POETRY_VENV/bin/pip install poetry==$POETRY_VERSION

ENV PATH="$POETRY_VENV/bin:$PATH"

# Copy dependency files
COPY pyproject.toml ./

# Install dependencies (without dev dependencies for production)
RUN poetry config virtualenvs.create false \
    && poetry install --no-interaction --no-ansi --no-root --only main

# Stage 2: Runtime
FROM python:3.10-slim as runtime

WORKDIR /app

# Create non-root user for security
RUN groupadd --gid 1000 mluser \
    && useradd --uid 1000 --gid 1000 -m mluser

# Copy installed packages from builder
COPY --from=builder /usr/local/lib/python3.10/site-packages /usr/local/lib/python3.10/site-packages
COPY --from=builder /usr/local/bin /usr/local/bin

# Copy application code
COPY --chown=mluser:mluser src/ ./src/
COPY --chown=mluser:mluser data/ ./data/

# Create directories for models and outputs
RUN mkdir -p models outputs logs \
    && chown -R mluser:mluser models outputs logs

# Switch to non-root user
USER mluser

# Set environment variables
ENV PYTHONPATH=/app
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Health check
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \
    CMD python -c "import src; print('healthy')" || exit 1

# Default command
CMD ["python", "-m", "src.train", "--model", "random_forest"]

# Labels
LABEL maintainer="Your Name <your.email@example.com>"
LABEL version="0.1.0"
LABEL description="Car Price Prediction ML Project"
