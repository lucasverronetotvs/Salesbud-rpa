from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from src.config.settings import settings


class DriverFactory:
    @staticmethod
    def create_chrome_driver(headless: bool | None = None) -> webdriver.Chrome:
        options = Options()
        is_headless = settings.headless if headless is None else headless
        if is_headless:
            options.add_argument("--headless=new")
        options.add_argument("--start-maximized")
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        driver = webdriver.Chrome(options=options)
        driver.implicitly_wait(0)
        return driver
