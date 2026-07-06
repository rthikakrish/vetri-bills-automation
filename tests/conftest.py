import pytest
from utils.driver_factory import DriverFactory
from utils.config import BROWSER
from pages.login_page import LoginPage
from utils.test_data import LoginData


@pytest.fixture()
def driver():
    drv = DriverFactory.get_driver(BROWSER)
    yield drv
    drv.quit()


@pytest.fixture()
def logged_in_driver(driver):
    """Returns a driver that is already logged in - use for tests on
    Billing, Inventory, Invoices, Sales Reports, Settings pages."""
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login(LoginData.VALID_USERNAME, LoginData.VALID_PASSWORD)
    login_page.wait_for_url_contains("dashboard")
    return driver
