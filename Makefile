.PHONY: dev test lint format check

app:
	uv run uvicorn src.main:app --reload --port 8000

test:
	uv run pytest -v

lint:
	uv run ruff check .

format:
	uv run ruff format .

check-types:
	uv run mypy .

quality: lint check-types test

run:
	uv run python -m src.main


.PHONY: install-hooks check pre-commit

# Установка pre-commit хуков
install-hooks:
	uv run pre-commit install --hook-type pre-commit --hook-type pre-push

# Запуск pre-commit на всех файлах
check:
	uv run pre-commit run --all-files

# Быстрая проверка (только измененные файлы)
pre-commit:
	uv run pre-commit run

# Обновление pre-commit хуков
update-hooks:
	uv run pre-commit autoupdate