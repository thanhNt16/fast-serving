.PHONY: install dev test clean lint format

# Default python version to use with uv
PYTHON_VERSION := 3.9

install:
	@echo "Installing dependencies with uv..."
	uv sync

dev:
	@echo "Starting development server..."
	uv run uvicorn src.entrypoints.api.main:app --reload --host 0.0.0.0 --port 8000

test:
	@echo "Running tests..."
	uv run pytest tests

lint:
	@echo "Running linting and style checks..."
	uv run ruff check .
	uv run ruff format --check .

format:
	@echo "Running formatting and lint fixing..."
	uv run ruff check --fix .
	uv run ruff format .

clean:
	@echo "Cleaning up..."
	rm -rf .venv
	find . -type d -name "__pycache__" -exec rm -rf {} +
