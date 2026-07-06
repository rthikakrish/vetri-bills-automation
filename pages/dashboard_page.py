from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from utils.config import URLS


class DashboardPage(BasePage):
    PAGE_TITLE = (By.XPATH, "//h2[contains(text(),'Dashboard')]")
    NAV_BILLING = (By.PARTIAL_LINK_TEXT, "Billing")
    NAV_INVENTORY = (By.PARTIAL_LINK_TEXT, "Inventory")
    NAV_INVOICES = (By.PARTIAL_LINK_TEXT, "Invoices")
    NAV_SALES_REPORTS = (By.PARTIAL_LINK_TEXT, "Sales Report")
    NAV_SETTINGS = (By.PARTIAL_LINK_TEXT, "Settings")
    SUMMARY_CARDS = (By.CSS_SELECTOR, "div.grad-blue, div.grad-red, div.grad-green, div.grad-orange")

    def load(self):
        self.open(URLS["dashboard"])

    def is_loaded(self):
        return self.is_displayed(self.PAGE_TITLE)

    def go_to_billing(self):
        self.click(self.NAV_BILLING)

    def go_to_inventory(self):
        self.click(self.NAV_INVENTORY)

    def go_to_invoices(self):
        self.click(self.NAV_INVOICES)

    def go_to_sales_reports(self):
        self.click(self.NAV_SALES_REPORTS)

    def go_to_settings(self):
        self.click(self.NAV_SETTINGS)

    def get_summary_card_count(self):
        return self.element_count(self.SUMMARY_CARDS)
