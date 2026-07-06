from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from utils.config import IMPLICIT_WAIT, HEADLESS


class DriverFactory:
    @staticmethod
    def get_driver(browser="chrome"):
        browser = browser.lower()

        if browser == "chrome":
            options = Options()
            if HEADLESS:
                options.add_argument("--headless=new")
            options.add_argument("--start-maximized")
            options.add_argument("--disable-notifications")
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
            driver = webdriver.Chrome(options=options)
        else:
            raise ValueError(f"Unsupported browser: {browser}")

        driver.maximize_window()
        driver.implicitly_wait(IMPLICIT_WAIT)
        return driver
