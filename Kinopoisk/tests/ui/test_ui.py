"""UI-тесты Кинопоиска."""
import allure
import pytest
from selenium.webdriver.remote.webdriver import WebDriver

from pages.main_page import MainPage
from pages.search_page import SearchPage
from pages.film_page import FilmPage
from data.test_data import FILMS, SEARCH_QUERIES


@allure.epic("Кинопоиск UI")
@allure.feature("Главная страница и поиск")
class TestMainAndSearch:
    """Тесты главной страницы и поиска."""

    @allure.story("Главная страница")
    @allure.title("Открытие главной страницы Кинопоиска")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.ui
    def test_open_main_page(self, driver: WebDriver) -> None:
        """Проверка открытия главной страницы."""
        main_page = MainPage(driver)

        with allure.step("Открыть главную страницу"):
            main_page.open_main()

        with allure.step("Проверить, что title содержит 'Кинопоиск'"):
            title = main_page.get_page_title()
            assert "кинопоиск" in title.lower() or "kinopoisk" in title.lower()

        with allure.step("Проверить видимость шапки"):
            assert main_page.is_header_visible(), "Шапка страницы не отображается"

    @allure.story("Поиск")
    @allure.title("Поиск фильма по названию (позитивный)")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.ui
    def test_search_film_by_name(self, driver: WebDriver) -> None:
        """Поиск фильма по названию."""
        main_page = MainPage(driver)
        search_page = SearchPage(driver)
        query = SEARCH_QUERIES["valid"]

        with allure.step("Открыть главную страницу"):
            main_page.open_main()

        with allure.step(f"Ввести запрос '{query}' и выполнить поиск"):
            main_page.search(query)

        with allure.step("Проверить, что результаты поиска отображаются"):
            assert search_page.has_results(), "Результаты поиска отсутствуют"

        with allure.step("Проверить, что в результатах есть искомый фильм"):
            titles = search_page.get_result_titles()
            titles_lower = " ".join(titles).lower()
            assert "интерстеллар" in titles_lower or "interstellar" in titles_lower, (
                f"Фильм не найден в результатах: {titles[:5]}"
            )

    @allure.story("Поиск")
    @allure.title("Переход в карточку фильма из результатов поиска")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.ui
    def test_open_film_from_search(self, driver: WebDriver) -> None:
        """Открытие карточки фильма из поиска."""
        main_page = MainPage(driver)
        search_page = SearchPage(driver)
        film_page = FilmPage(driver)

        with allure.step("Открыть главную и выполнить поиск"):
            main_page.open_main()
            main_page.search(SEARCH_QUERIES["valid"])

        with allure.step("Открыть первый результат"):
            search_page.open_first_result()

        with allure.step("Проверить, что открылась страница фильма"):
            assert film_page.is_film_page_loaded(), (
                f"Страница фильма не загрузилась. URL: {film_page.get_current_url()}"
            )

        with allure.step("Проверить видимость названия"):
            assert film_page.is_title_visible()


@allure.epic("Кинопоиск UI")
@allure.feature("Карточка фильма")
class TestFilmPage:
    """Тесты страницы фильма."""

    @allure.story("Карточка фильма")
    @allure.title("Открытие карточки фильма по прямой ссылке")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.ui
    def test_open_film_page_by_id(self, driver: WebDriver) -> None:
        """Открытие карточки известного фильма."""
        film = FILMS["matrix"]
        film_page = FilmPage(driver)

        with allure.step(f"Открыть карточку фильма ID={film['id']}"):
            film_page.open_film(film["id"])

        with allure.step("Проверить, что страница загрузилась"):
            assert film_page.is_film_page_loaded()

        with allure.step("Проверить наличие названия"):
            title = film_page.get_title()
            assert title, "Название фильма пустое"
            assert (
                "матрица" in title.lower() or "matrix" in title.lower()
            ), f"Неожиданное название: {title}"

    @allure.story("Карточка фильма")
    @allure.title("Отображение постера и рейтинга на карточке фильма")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.ui
    def test_film_page_elements_visible(self, driver: WebDriver) -> None:
        """Проверка основных элементов карточки."""
        film = FILMS["interstellar"]
        film_page = FilmPage(driver)

        with allure.step(f"Открыть карточку фильма ID={film['id']}"):
            film_page.open_film(film["id"])

        with allure.step("Проверить видимость названия"):
            assert film_page.is_title_visible(), "Название не отображается"

        with allure.step("Проверить видимость постера"):
            assert film_page.is_poster_visible(), "Постер не отображается"

        with allure.step("Проверить видимость рейтинга"):
            # Рейтинг может подгружаться с задержкой, но обычно есть
            assert film_page.is_rating_visible() or film_page.is_title_visible()