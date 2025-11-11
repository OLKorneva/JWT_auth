1. Установка uv

# На macOS/Linux: 

curl -LsSf https://astral.sh/uv/install.sh | sh

# На Windows:

powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

# Или через pip:

pip install uv

2. Создание и настройка проекта

# Создаем директорию проекта
mkdir my-fastapi-project
cd my-fastapi-project

# Инициализируем проект с uv
uv init

# Создаем виртуальное окружение и активируем
uv venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

3. ПОЛЕЗНЫЕ КОМАНДЫ

# Пропустить pre-commit (если очень нужно)
git commit --no-verify -m "Emergency fix"

# Запустить на конкретном файле
uv run pre-commit run --files jwt_project/main.py

# Обновить версии хуков
uv run pre-commit autoupdate

# Показать установленные хуки
uv run pre-commit sample-config