import pytest
from pages.login_page import LoginPage
from utils.test_data import LoginData


class TestLogin:

    def test_valid_login(self, driver):
        login_page = LoginPage(driver)
        login_page.load()
        login_page.login(LoginData.VALID_USERNAME, LoginData.VALID_PASSWORD)
        assert login_page.is_logged_in()

    def test_invalid_username(self, driver):
        login_page = LoginPage(driver)
        login_page.load()
        login_page.login(LoginData.INVALID_USERNAME, LoginData.VALID_PASSWORD)
        assert not login_page.is_logged_in()

    def test_invalid_password(self, driver):
        login_page = LoginPage(driver)
        login_page.load()
        login_page.login(LoginData.VALID_USERNAME, LoginData.INVALID_PASSWORD)
        assert not login_page.is_logged_in()

    def test_blank_credentials(self, driver):
        login_page = LoginPage(driver)
        login_page.load()
        login_page.login(LoginData.BLANK, LoginData.BLANK)
        assert not login_page.is_logged_in()

    def test_logout(self, logged_in_driver):
        login_page = LoginPage(logged_in_driver)
        login_page.logout()
        assert not login_page.is_logged_in()
