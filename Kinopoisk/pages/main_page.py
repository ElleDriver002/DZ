"""Главная страница Кинопоиска."""
from typing import Tuple

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.remote.webdriver import WebDriver

from pages.base_page import BasePage
from config.config import Config


class MainPage(BasePage):
    """Главная страница."""

    # Локаторы
    SEARCH_INPUT: Tuple[str, str] = (
        By.CSS_SELECTOR,
        "input[name='kp_query'], input[placeholder*='фильм'], "
        "input[data-tid*='search'], .header-search-input, "
        "input[type='search']",
    )
    # Более надёжный вариант для текущего Кинопоиска
    SEARCH_INPUT_ALT: Tuple[str, str] = (
        By.CSS_SELECTOR,
        "input[name='kp_query']",
    )
    LOGO: Tuple[str, str] = (By.CSS_SELECTOR, "a[href='/'], .header-logo, [data-tid='logo']")
    HEADER: Tuple[str, str] = (By.CSS_SELECTOR, "header, .header, [class*='header']")

    def __init__(self, driver: WebDriver) -> None:
        super().__init__(driver)

    def open_main(self) -> None:
        """Открыть главную страницу."""
        self.open("/")

    def search(self, query: str) -> None:
        """Выполнить поиск по запросу."""
        # Пробуем основной локатор, затем альтернативный
        try:
            search_field = self.find_element(self.SEARCH_INPUT_ALT)
        except Exception:
            search_field = self.find_element(self.SEARCH_INPUT)

        search_field.clear()
        search_field.send_keys(query)
        search_field.send_keys(Keys.ENTER)

    def is_header_visible(self) -> bool:
        """Проверить, что шапка страницы отображается."""
        return self.is_element_visible(self.HEADER)

    def get_page_title(self) -> str:
        """Получить title страницы."""
        return self.get_title()