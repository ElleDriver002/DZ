"""Страница результатов поиска."""
from typing import Tuple, List

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement

from pages.base_page import BasePage


class SearchPage(BasePage):
    """Страница результатов поиска."""

    # Результаты поиска
    SEARCH_RESULTS: Tuple[str, str] = (
        By.CSS_SELECTOR,
        ".search-results, [class*='search'], .film-item, "
        "div[data-tid*='film'], a[href*='/film/']",
    )
    RESULT_TITLES: Tuple[str, str] = (
        By.CSS_SELECTOR,
        ".name, .film-title, [class*='title'], a[href*='/film/'] span, "
        "div[class*='styles_mainTitle']",
    )
    EMPTY_RESULT: Tuple[str, str] = (
        By.XPATH,
        "//*[contains(text(), 'ничего не найдено') or contains(text(), 'Ничего не найдено') "
        "or contains(text(), 'не найдено')]",
    )
    FIRST_RESULT_LINK: Tuple[str, str] = (
        By.CSS_SELECTOR,
        "a[href*='/film/']",
    )

    def __init__(self, driver: WebDriver) -> None:
        super().__init__(driver)

    def get_results_count(self) -> int:
        """Количество найденных результатов (ссылок на фильмы)."""
        try:
            elements = self.find_elements(self.FIRST_RESULT_LINK)
            return len(elements)
        except Exception:
            return 0

    def get_result_titles(self) -> List[str]:
        """Список названий в результатах поиска."""
        try:
            elements = self.find_elements(self.RESULT_TITLES)
            return [el.text.strip() for el in elements if el.text.strip()]
        except Exception:
            return []

    def is_empty_result(self) -> bool:
        """Проверить, что результатов нет."""
        return self.is_element_visible(self.EMPTY_RESULT, timeout=5)

    def open_first_result(self) -> None:
        """Открыть первый результат поиска."""
        self.click(self.FIRST_RESULT_LINK)

    def has_results(self) -> bool:
        """Есть ли результаты поиска."""
        return self.get_results_count() > 0