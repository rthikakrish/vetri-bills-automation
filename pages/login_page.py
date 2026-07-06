from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from pages.base_page import BasePage
from utils.config import URLS


class LoginPage(BasePage):
    USERNAME_INPUT = (By.NAME, "email")
    PASSWORD_INPUT = (By.NAME, "password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".bg-red-50, .text-danger, [class*='error']")
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(.,'Logout')]")
    LOGOUT_CONFIRM = (By.XPATH, "//a[contains(@href,'/logout/')]")

    def load(self):
        self.open(URLS["login"])

    def login(self, username, password):
        self.type_text(self.USERNAME_INPUT, username)
        self.type_text(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)
        try:
            self.wait_for_url_contains("dashboard")
        except TimeoutException:
            pass

    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)

    def is_error_displayed(self):
        return self.is_displayed(self.ERROR_MESSAGE)

    def is_logged_in(self):
        return "dashboard" in self.get_current_url()

    def logout(self):
        self.click(self.LOGOUT_BUTTON)
        self.click(self.LOGOUT_CONFIRM)
        self.wait_for_url_contains("/")
