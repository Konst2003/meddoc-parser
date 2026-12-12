.PHONY: install run lint format check

install:
	.venv/bin/pip install -r requirements.txt

run:
	.venv/bin/uvicorn serving.app.main:app --reload

lint:
	.venv/bin/ruff check .

format:
	.venv/bin/ruff format .

check:
	.venv/bin/ruff check .
	.venv/bin/ruff format --check .
