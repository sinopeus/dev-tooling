.PHONY: setup hooks test lint format fix pre-commit train

setup:
	uv sync

hooks:
	uv run pre-commit install

test:
	uv run pytest

lint:
	uv run ruff check .

format:
	uv run ruff format .

fix:
	uv run ruff check . --fix

pre-commit:
	uv run pre-commit run --all-files

train:
	uv run python -m churn_demo.train
