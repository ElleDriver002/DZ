"""Тестовые данные для UI и API тестов."""

# Известные фильмы (id из Кинопоиска)
FILMS = {
    "matrix": {
        "id": 301,
        "name_ru": "Матрица",
        "name_en": "The Matrix",
        "year": 1999,
    },
    "interstellar": {
        "id": 258687,
        "name_ru": "Интерстеллар",
        "name_en": "Interstellar",
        "year": 2014,
    },
    "inception": {
        "id": 447301,
        "name_ru": "Начало",
        "name_en": "Inception",
        "year": 2010,
    },
}

# Поисковые запросы
SEARCH_QUERIES = {
    "valid": "Интерстеллар",
    "partial": "Матриц",
    "english": "Inception",
    "empty": "",
    "invalid": "qwertyuiopasdfghjklzxcvbnm1234567890",
}

# Невалидные данные для негативных API-тестов
INVALID_FILM_ID = 999999999
INVALID_TOKEN = "invalid_token_12345"