from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from utils.config import URLS


class SettingsPage(BasePage):
    PAGE_TITLE = (By.XPATH, "//h2[contains(text(),'Settings')]")
    SHOP_NAME_INPUT = (By.NAME, "shop_name")
    SAVE_BUTTON = (By.XPATH, "//button[contains(.,'Save Details')]")

    def load(self):
        self.open(URLS["settings"])

    def is_loaded(self):
        return self.is_displayed(self.PAGE_TITLE)

    def update_company_details(self, company_name, email=None, phone=None):
        self.type_text(self.SHOP_NAME_INPUT, company_name)
        self.click(self.SAVE_BUTTON)

    def is_success_message_displayed(self):
        return self.get_attribute(self.SHOP_NAME_INPUT, "value") != ""

    def get_shop_name(self):
        return self.get_attribute(self.SHOP_NAME_INPUT, "value")
