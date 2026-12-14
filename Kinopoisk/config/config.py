"""Конфигурация проекта."""
import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Основные настройки."""

    # UI
    BASE_URL: str = os.getenv("BASE_URL", "https://www.kinopoisk.ru")
    IMPLICIT_WAIT: int = 5
    EXPLICIT_WAIT: int = 15

    # API
    API_BASE_URL: str = os.getenv(
        "API_BASE_URL", "https://kinopoiskapiunofficial.tech"
    )
    API_TOKEN: str = os.getenv("API_TOKEN", "")

    # Браузер
    BROWSER: str = os.getenv("BROWSER", "chrome")
    HEADLESS: bool = os.getenv("HEADLESS", "true").lower() == "true"

    @classmethod
    def get_headers(cls) -> dict[str, str]:
        """Заголовки для API-запросов."""
        return {
            "X-API-KEY": cls.API_TOKEN,
            "Content-Type": "application/json",
            "Accept": "application/json",
        }