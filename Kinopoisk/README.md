# Автотесты Кинопоиска (Кинопоиск / Kinopoisk)

Дипломный проект по автоматизации тестирования веб-приложения [Кинопоиск](https://www.kinopoisk.ru/).

## Описание

Проект содержит:
- **UI-автотесты** (Selenium + pytest) — не менее 5 тестов
- **API-автотесты** (Requests + pytest) — не менее 5 тестов
- Отчёты **Allure**
- Паттерн **Page Object**
- Конфигурация через `.env`

### Ключевые функции, которые покрыты

1. Поиск фильма по названию
2. Просмотр карточки фильма
3. Получение данных через REST API (фильм по ID, поиск, топ)

## Стек

- Python 3.10+
- pytest
- Selenium 4
- Requests
- Allure
- webdriver-manager
- python-dotenv

## Структура проекта

```
kinopoisk_autotests/
├── config/
│   └── config.py          # Настройки
├── data/
│   └── test_data.py       # Тестовые данные
├── pages/                 # Page Object
│   ├── base_page.py
│   ├── main_page.py
│   ├── search_page.py
│   └── film_page.py
├── tests/
│   ├── api/
│   │   └── test_api.py    # API-тесты
│   └── ui/
│       └── test_ui.py     # UI-тесты
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .env.example
└── README.md
```

## Подготовка

### 1. Клонировать репозиторий

```bash
git clone <ваш-репозиторий>
cd kinopoisk_autotests
```

### 2. Создать виртуальное окружение

```bash
python -m venv .venv
source .venv/bin/activate   # Linux/macOS
# или
.venv\Scripts\activate      # Windows
```

### 3. Установить зависимости

```bash
pip install -r requirements.txt
```

### 4. Получить API-токен

1. Зарегистрируйтесь на [kinopoiskapiunofficial.tech](https://kinopoiskapiunofficial.tech)
2. Скопируйте токен из личного кабинета
3. Создайте файл `.env` на основе `.env.example`:

```bash
cp .env.example .env
```

Отредактируйте `.env`:

```
API_TOKEN=ваш_реальный_токен
BASE_URL=https://www.kinopoisk.ru
API_BASE_URL=https://kinopoiskapiunofficial.tech
HEADLESS=true
```

## Запуск тестов

### Все тесты

```bash
pytest
```

### Только UI

```bash
pytest -m ui
```

### Только API

```bash
pytest -m api
```

### С отчётом Allure

```bash
pytest --alluredir=allure-results
allure serve allure-results
```

### Headless / headed

В `.env` или переменной окружения:

```
HEADLESS=false   # показывать браузер
```

## Маркеры

| Маркер | Описание          |
|--------|-------------------|
| `ui`   | UI-тесты Selenium |
| `api`  | API-тесты Requests|

## Примечания

- API требует токен (бесплатный лимит ~500 запросов/сутки).
- UI-тесты используют `webdriver-manager` — драйвер скачивается автоматически.
- Все ожидания — явные (`WebDriverWait`), `time.sleep()` не используется.
- Чувствительные данные вынесены в `.env` (файл в `.gitignore`).

## Автор

Дипломный проект курса по тестированию (Skypro / аналог).
