"""Страница карточки фильма."""
from typing import Tuple

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from pages.base_page import BasePage
from config.config import Config


class FilmPage(BasePage):
    """Карточка фильма."""

    # Основные элементы карточки
    FILM_TITLE: Tuple[str, str] = (
        By.CSS_SELECTOR,
        "h1, [data-tid='movie-title'], .styles_title, "
        "span[class*='styles_title'], [class*='film-title']",
    )
    FILM_YEAR: Tuple[str, str] = (
        By.CSS_SELECTOR,
        "[class*='year'], a[href*='year'], span[class*='year']",
    )
    RATING: Tuple[str, str] = (
        By.CSS_SELECTOR,
        "[class*='rating'], [data-tid*='rating'], "
        "span[class*='styles_rating'], .film-rating",
    )
    POSTER: Tuple[str, str] = (
        By.CSS_SELECTOR,
        "img[class*='poster'], img[alt*='постер'], "
        "[class*='poster'] img, img[src*='poster']",
    )
    DESCRIPTION: Tuple[str, str] = (
        By.CSS_SELECTOR,
        "[class*='description'], [data-tid*='description'], "
        "p[class*='styles_paragraph'], .film-description",
    )
    GENRES: Tuple[str, str] = (
        By.CSS_SELECTOR,
        "a[href*='/lists/movies/genre'], [class*='genre']",
    )

    def __init__(self, driver: WebDriver) -> None:
        super().__init__(driver)

    def open_film(self, film_id: int) -> None:
        """Открыть карточку фильма по ID."""
        self.open(f"/film/{film_id}/")

    def get_title(self) -> str:
        """Название фильма."""
        return self.get_text(self.FILM_TITLE)

    def is_title_visible(self) -> bool:
        """Отображается ли название."""
        return self.is_element_visible(self.FILM_TITLE)

    def is_poster_visible(self) -> bool:
        """Отображается ли постер."""
        return self.is_element_visible(self.POSTER)

    def is_rating_visible(self) -> bool:
        """Отображается ли рейтинг."""
        return self.is_element_visible(self.RATING)

    def get_current_film_url(self) -> str:
        """URL текущей карточки."""
        return self.get_current_url()

    def is_film_page_loaded(self) -> bool:
        """Проверить, что страница фильма загрузилась."""
        return (
            self.is_title_visible()
            and "/film/" in self.get_current_url()
        )