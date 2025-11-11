from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent.parent
ENV_FILE = PROJECT_ROOT / ".env"


class ServerSettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=str(ENV_FILE),      # Указывает файл .env для загрузки переменных
        env_ignore_empty=True,       # Игнорирует пустые значения в .env
        extra="ignore"               # Игнорирует лишние поля не описанные в классе
    )
    HOST: str = "0.0.0.0"           # Хост по умолчанию
    PORT: int = 8000                # Порт по умолчанию
    RELOAD: bool = True             # Автоперезагрузка (False для продакшена)
    LOG_LEVEL: str = "info"         # Уровень логирования
    USE_COLORS: bool = True         # Цветные логи


class Settings(BaseSettings):
    server: ServerSettings = ServerSettings()

settings = Settings()