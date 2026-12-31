from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from src.config.settings import settings


class BasePage:
    def __init__(self, driver: WebDriver, timeout: int | None = None):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout or settings.browser_timeout)

    def wait_visible(self, locator: tuple[By, str]):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_clickable(self, locator: tuple[By, str]):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def safe_click(self, locator: tuple[By, str]):
        self.wait_clickable(locator).click()

    def safe_type(self, locator: tuple[By, str], text: str, clear: bool = True):
        element = self.wait_visible(locator)
        if clear:
            element.clear()
        element.send_keys(text)
