.PHONY: setup test lint format fix train

setup:
	uv sync

test:
	uv run pytest

lint:
	uv run ruff check .

format:
	uv run ruff format .

fix:
	uv run ruff check . --fix

train:
	uv run python -m churn_demo.train
