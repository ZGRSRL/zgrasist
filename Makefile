.PHONY: dev migrate up down fmt

dev:
	uvicorn app.main:app --reload --port 8000

migrate:
	alembic upgrade head

revision:
	alembic revision --autogenerate -m "auto"

fmt:
	ruff check --fix || true
	ruff format || true
