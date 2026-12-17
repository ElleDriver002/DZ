# Автотесты Кинопоиска

Дипломный проект по автоматизации тестирования веб-приложения [Кинопоиск](https://www.kinopoisk.ru/).

Используется единый API: **https://api.kinopoisk.dev**.

## Стек
- Python 3.10+
- pytest
- Requests
- Selenium / Playwright
- Allure
- Page Object

## Установка
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Вставить свой токен от @kinopoiskdev_bot в .env
```

## Запуск
```bash
pytest
pytest -m api
pytest -m ui
pytest --alluredir=allure-results
allure serve allure-results
```

## Документация дипломной работы
- [Основная документация](https://olya-zimina-skypro.yonote.ru/share/af913d73-9dcf-48a8-9203-6bbcc54a76a2)
- [Дополнительные материалы](https://olya-zimina-skypro.yonote.ru/share/b8823811-ed25-4319-977c-4c9c7e8e5c2a)

## Автор
Дипломный проект курса по тестированию (Skypro).
