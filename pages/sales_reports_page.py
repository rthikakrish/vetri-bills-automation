from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from utils.config import URLS


class SalesReportsPage(BasePage):
    PAGE_TITLE = (By.XPATH, "//h2[contains(text(),'Sales Reports')]")
    PERIOD_FILTER = (By.CSS_SELECTOR, "select[onchange*='range']")
    EXPORT_BUTTON = (By.XPATH, "//button[contains(.,'Export to Excel')]")
    TOTAL_SALES_VALUE = (By.XPATH, "//p[contains(text(),'Total Sales')]/following-sibling::h3[1]")
    TOP_PRODUCTS = (By.XPATH, "//h3[contains(text(),'Top Selling')]/following::div[contains(@class,'flex')]")
    SALES_CHART = (By.ID, "salesTrendChart")

    def load(self):
        self.open(URLS["sales_reports"])

    def is_loaded(self):
        return self.is_displayed(self.PAGE_TITLE)

    def filter_by_date_range(self, start_date=None, end_date=None):
        self.select_dropdown_by_value(self.PERIOD_FILTER, "30")

    def get_total_sales_value(self):
        return self.get_text(self.TOTAL_SALES_VALUE)

    def get_report_row_count(self):
        return self.element_count(self.TOP_PRODUCTS)

    def export_report(self):
        self.click(self.EXPORT_BUTTON)

    def is_chart_displayed(self):
        return self.is_displayed(self.SALES_CHART)
