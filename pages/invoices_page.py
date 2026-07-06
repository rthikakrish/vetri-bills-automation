from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from utils.config import URLS


class InvoicesPage(BasePage):
    PAGE_TITLE = (By.XPATH, "//h2[contains(text(),'Invoices')]")
    SEARCH_INPUT = (By.ID, "searchInput")
    INVOICE_ROWS = (By.CSS_SELECTOR, ".invoice-row")
    VIEW_DETAILS_BUTTON = (By.CSS_SELECTOR, "button[title='View Details']")
    STATUS_FILTER = (By.ID, "statusFilter")
    INVOICE_DETAIL_MODAL = (By.ID, "viewInvoiceModal")
    NO_RESULTS_MESSAGE = (By.ID, "noResultsMessage")

    def load(self):
        self.open(URLS["invoices"])

    def is_loaded(self):
        return self.is_displayed(self.PAGE_TITLE)

    def search_invoice(self, invoice_id):
        self.type_text(self.SEARCH_INPUT, invoice_id)

    def filter_by_status(self, status_text):
        self.select_dropdown_by_text(self.STATUS_FILTER, status_text)

    def get_invoice_count(self):
        visible = [
            row for row in self.driver.find_elements(*self.INVOICE_ROWS)
            if row.is_displayed()
        ]
        return len(visible)

    def view_first_invoice(self):
        self.click(self.VIEW_DETAILS_BUTTON)

    def is_invoice_detail_visible(self):
        modal = self.find(self.INVOICE_DETAIL_MODAL)
        return "hidden" not in (modal.get_attribute("class") or "")

    def is_no_results_displayed(self):
        return self.is_displayed(self.NO_RESULTS_MESSAGE) or self.get_invoice_count() == 0
