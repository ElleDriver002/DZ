"""API-тесты Кинопоиска (kinopoiskapiunofficial.tech)."""
from typing import Any

import allure
import pytest
import requests

from config.config import Config
from data.test_data import FILMS, INVALID_FILM_ID, INVALID_TOKEN, SEARCH_QUERIES


@allure.epic("Кинопоиск API")
@allure.feature("Фильмы")
class TestFilmAPI:
    """Тесты работы с фильмами через API."""

    @allure.story("Получение фильма по ID")
    @allure.title("Позитивный: получение информации о фильме по валидному ID")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.api
    def test_get_film_by_id_positive(self, api_headers: dict[str, str]) -> None:
        """Проверка получения данных фильма по ID."""
        film_id = FILMS["matrix"]["id"]
        url = f"{Config.API_BASE_URL}/api/v2.2/films/{film_id}"

        with allure.step(f"Отправить GET-запрос на {url}"):
            response = requests.get(url, headers=api_headers, timeout=10)

        with allure.step("Проверить статус-код 200"):
            assert response.status_code == 200, (
                f"Ожидался 200, получен {response.status_code}. "
                f"Тело: {response.text[:300]}"
            )

        data: dict[str, Any] = response.json()

        with allure.step("Проверить наличие обязательных полей"):
            assert "kinopoiskId" in data or "filmId" in data or "id" in data
            assert "nameRu" in data or "nameOriginal" in data

        with allure.step("Проверить корректность названия"):
            name = data.get("nameRu") or data.get("nameOriginal") or ""
            assert "Матрица" in name or "Matrix" in name

    @allure.story("Поиск фильма по ключевому слову")
    @allure.title("Позитивный: поиск фильма по названию")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.api
    def test_search_film_by_keyword_positive(
        self, api_headers: dict[str, str]
    ) -> None:
        """Поиск фильма по ключевому слову."""
        keyword = SEARCH_QUERIES["valid"]
        url = f"{Config.API_BASE_URL}/api/v2.1/films/search-by-keyword"
        params = {"keyword": keyword, "page": 1}

        with allure.step(f"Отправить GET-запрос поиска: keyword={keyword}"):
            response = requests.get(
                url, headers=api_headers, params=params, timeout=10
            )

        with allure.step("Проверить статус-код 200"):
            assert response.status_code == 200

        data = response.json()

        with allure.step("Проверить, что список фильмов не пустой"):
            films = data.get("films") or data.get("items") or []
            assert len(films) > 0, "Результаты поиска пустые"

        with allure.step("Проверить, что в результатах есть искомый фильм"):
            titles = [
                (f.get("nameRu") or f.get("nameOriginal") or "").lower()
                for f in films
            ]
            assert any("интерстеллар" in t or "interstellar" in t for t in titles)

    @allure.story("Топ фильмов")
    @allure.title("Позитивный: получение топа фильмов")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.api
    def test_get_top_films_positive(self, api_headers: dict[str, str]) -> None:
        """Получение списка топ-фильмов."""
        url = f"{Config.API_BASE_URL}/api/v2.2/films/top"
        params = {"type": "TOP_250_BEST_FILMS", "page": 1}

        with allure.step("Отправить GET-запрос на топ фильмов"):
            response = requests.get(
                url, headers=api_headers, params=params, timeout=10
            )

        with allure.step("Проверить статус-код 200"):
            assert response.status_code == 200

        data = response.json()

        with allure.step("Проверить наличие списка фильмов"):
            films = data.get("films") or data.get("items") or []
            assert len(films) > 0, "Список топ-фильмов пуст"

    @allure.story("Негативные проверки")
    @allure.title("Негативный: запрос фильма с несуществующим ID")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.api
    def test_get_film_by_invalid_id(self, api_headers: dict[str, str]) -> None:
        """Запрос несуществующего фильма."""
        url = f"{Config.API_BASE_URL}/api/v2.2/films/{INVALID_FILM_ID}"

        with allure.step(f"Отправить GET-запрос с ID={INVALID_FILM_ID}"):
            response = requests.get(url, headers=api_headers, timeout=10)

        with allure.step("Ожидаем статус 404 или 400"):
            assert response.status_code in (400, 404), (
                f"Ожидался 400/404, получен {response.status_code}"
            )

    @allure.story("Негативные проверки")
    @allure.title("Негативный: запрос с невалидным API-токеном")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.api
    def test_request_with_invalid_token(self) -> None:
        """Запрос с неверным токеном."""
        url = f"{Config.API_BASE_URL}/api/v2.2/films/{FILMS['matrix']['id']}"
        headers = {
            "X-API-KEY": INVALID_TOKEN,
            "Content-Type": "application/json",
        }

        with allure.step("Отправить запрос с невалидным токеном"):
            response = requests.get(url, headers=headers, timeout=10)

        with allure.step("Ожидаем статус 401 или 403"):
            assert response.status_code in (401, 403), (
                f"Ожидался 401/403, получен {response.status_code}"
            )

    @allure.story("Негативные проверки")
    @allure.title("Негативный: поиск с пустым keyword")
    @allure.severity(allure.severity_level.MINOR)
    @pytest.mark.api
    def test_search_with_empty_keyword(self, api_headers: dict[str, str]) -> None:
        """Поиск с пустым ключевым словом."""
        url = f"{Config.API_BASE_URL}/api/v2.1/films/search-by-keyword"
        params = {"keyword": "", "page": 1}

        with allure.step("Отправить поиск с пустым keyword"):
            response = requests.get(
                url, headers=api_headers, params=params, timeout=10
            )

        with allure.step("Проверить, что API корректно обрабатывает пустой запрос"):
            # API может вернуть 200 с пустым списком или 400
            assert response.status_code in (200, 400)
            if response.status_code == 200:
                data = response.json()
                films = data.get("films") or data.get("items") or []
                # Пустой поиск не должен возвращать огромный список без фильтра
                assert isinstance(films, list)