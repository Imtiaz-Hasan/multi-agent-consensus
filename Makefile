.PHONY: test lint typecheck format all

all: format lint typecheck test

test:
	uv run pytest -v

lint:
	uv run ruff check src tests

format:
	uv run ruff format src tests

typecheck:
	uv run mypy --strict src tests
