"""Базовый Page Object."""
from typing import Tuple

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

from config.config import Config


class BasePage:
    """Базовый класс страницы."""

    def __init__(self, driver: WebDriver) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, Config.EXPLICIT_WAIT)

    def open(self, url: str = "") -> None:
        """Открыть страницу."""
        full_url = url if url.startswith("http") else f"{Config.BASE_URL}{url}"
        self.driver.get(full_url)

    def find_element(self, locator: Tuple[str, str]) -> WebElement:
        """Найти элемент с ожиданием видимости."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_elements(self, locator: Tuple[str, str]) -> list[WebElement]:
        """Найти несколько элементов."""
        self.wait.until(EC.presence_of_element_located(locator))
        return self.driver.find_elements(*locator)

    def click(self, locator: Tuple[str, str]) -> None:
        """Кликнуть по элементу."""
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def type_text(self, locator: Tuple[str, str], text: str) -> None:
        """Ввести текст в поле."""
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator: Tuple[str, str]) -> str:
        """Получить текст элемента."""
        return self.find_element(locator).text

    def is_element_visible(self, locator: Tuple[str, str], timeout: int = 5) -> bool:
        """Проверить видимость элемента."""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def get_current_url(self) -> str:
        """Текущий URL."""
        return self.driver.current_url

    def get_title(self) -> str:
        """Заголовок страницы."""
        return self.driver.title