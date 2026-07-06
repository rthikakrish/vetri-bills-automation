from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from utils.config import EXPLICIT_WAIT


class BasePage:
    """Common actions shared across all page objects."""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, EXPLICIT_WAIT)

    # ---------- Navigation ----------
    def open(self, url):
        self.driver.get(url)

    def get_current_url(self):
        return self.driver.current_url

    def refresh(self):
        self.driver.refresh()

    # ---------- Waits ----------
    def find(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_all(self, locator):
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def find_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def find_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_for_invisibility(self, locator):
        return self.wait.until(EC.invisibility_of_element_located(locator))

    def wait_for_url_contains(self, text):
        return self.wait.until(EC.url_contains(text))

    # ---------- Actions ----------
    def click(self, locator):
        self.find_clickable(locator).click()

    def type_text(self, locator, text, clear_first=True):
        element = self.find(locator)
        if clear_first:
            element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        return self.find(locator).text

    def get_attribute(self, locator, attribute):
        return self.find(locator).get_attribute(attribute)

    def select_dropdown_by_text(self, locator, text):
        from selenium.webdriver.support.ui import Select
        Select(self.find(locator)).select_by_visible_text(text)

    def select_dropdown_by_value(self, locator, value):
        from selenium.webdriver.support.ui import Select
        Select(self.find(locator)).select_by_value(value)

    # ---------- Checks ----------
    def is_displayed(self, locator):
        try:
            return self.find(locator).is_displayed()
        except (TimeoutException, NoSuchElementException):
            return False

    def is_element_present(self, locator):
        try:
            self.driver.find_element(*locator)
            return True
        except NoSuchElementException:
            return False

    def element_count(self, locator):
        return len(self.driver.find_elements(*locator))
