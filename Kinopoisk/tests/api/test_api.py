"""API-тесты Kinopoisk.dev."""
from typing import Any

import allure
import pytest
import requests

from config.config import Config
from data.test_data import FILMS, INVALID_FILM_ID, INVALID_TOKEN, SEARCH_QUERIES

API_URL = Config.API_BASE_URL.rstrip("/")
TIMEOUT = 20


@allure.feature("Kinopoisk API")
@allure.story("Получение информации о фильме")
@pytest.mark.api
def test_get_film_by_id(api_headers: dict[str, str]) -> None:
    """Проверка получения фильма по ID."""
    film_id = FILMS["matrix"]["id"]

    with allure.step(f"Отправить запрос на получение фильма {film_id}"):
        response = requests.get(
            f"{API_URL}/movie/{film_id}",
            headers=api_headers,
            timeout=TIMEOUT,
        )

    with allure.step("Проверить ответ API"):
        assert response.status_code == 200, response.text
        film: dict[str, Any] = response.json()
        assert film["id"] == film_id
        assert film.get("name") or film.get("alternativeName")


@allure.feature("Kinopoisk API")
@allure.story("Поиск фильма")
@pytest.mark.api
def test_search_film_by_keyword(api_headers: dict[str, str]) -> None:
    """Поиск фильма по названию."""
    keyword = SEARCH_QUERIES["valid"]

    with allure.step(f"Поиск по ключевому слову: {keyword}"):
        response = requests.get(
            f"{API_URL}/movie/search",
            headers=api_headers,
            params={"query": keyword, "page": 1},
            timeout=TIMEOUT,
        )

    assert response.status_code == 200, response.text
    data = response.json()
    docs = data.get("docs", [])
    assert len(docs) > 0
    titles = " ".join(
        (d.get("name") or "") + (d.get("alternativeName") or "") for d in docs
    )
    assert "интерстеллар" in titles.lower() or "interstellar" in titles.lower()


@allure.feature("Kinopoisk API")
@allure.story("Негативные сценарии")
@pytest.mark.api
def test_invalid_token() -> None:
    """Невалидный токен возвращает 401."""
    headers = {
        "X-API-KEY": INVALID_TOKEN,
        "Content-Type": "application/json",
    }
    response = requests.get(
        f"{API_URL}/movie/301",
        headers=headers,
        timeout=TIMEOUT,
    )
    assert response.status_code == 401


@allure.feature("Kinopoisk API")
@allure.story("Негативные сценарии")
@pytest.mark.api
def test_film_not_found(api_headers: dict[str, str]) -> None:
    """Несуществующий ID."""
    response = requests.get(
        f"{API_URL}/movie/{INVALID_FILM_ID}",
        headers=api_headers,
        timeout=TIMEOUT,
    )
    assert response.status_code in (400, 404)


@allure.feature("Kinopoisk API")
@allure.story("Получение списка фильмов")
@pytest.mark.api
def test_get_movies_list(api_headers: dict[str, str]) -> None:
    """Получение списка фильмов."""
    response = requests.get(
        f"{API_URL}/movie",
        headers=api_headers,
        params={"page": 1, "limit": 5},
        timeout=TIMEOUT,
    )
    assert response.status_code == 200
    data = response.json()
    assert "docs" in data
    assert len(data["docs"]) > 0


@allure.feature("Kinopoisk API")
@allure.story("Фильтрация")
@pytest.mark.api
def test_filter_by_year(api_headers: dict[str, str]) -> None:
    """Фильтрация по году."""
    response = requests.get(
        f"{API_URL}/movie",
        headers=api_headers,
        params={"year": 1999, "page": 1, "limit": 5},
        timeout=TIMEOUT,
    )
    assert response.status_code == 200
    data = response.json()
    assert len(data.get("docs", [])) > 0
