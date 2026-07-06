import time

from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from utils.config import URLS


class InventoryPage(BasePage):
    PAGE_TITLE = (By.XPATH, "//h2[contains(text(),'Inventory')]")
    ADD_ITEM_BUTTON = (By.XPATH, "//button[contains(.,'Add Product') and not(@type='submit')]")
    ITEM_NAME_INPUT = (By.CSS_SELECTOR, "#addProductModal input[name='name']")
    CATEGORY_SELECT = (By.CSS_SELECTOR, "#addProductModal select[name='category']")
    COST_PRICE_INPUT = (By.CSS_SELECTOR, "#addProductModal input[name='cost_price']")
    SELLING_PRICE_INPUT = (By.CSS_SELECTOR, "#addProductModal input[name='price']")
    STOCK_INPUT = (By.CSS_SELECTOR, "#addProductModal input[name='initial_stock']")
    SAVE_BUTTON = (By.CSS_SELECTOR, "#addProductModal button[type='submit']")
    SEARCH_INPUT = (By.ID, "searchInput")
    ITEM_ROWS = (By.CSS_SELECTOR, ".product-row")
    ADD_PRODUCT_MODAL = (By.ID, "addProductModal")
    LOW_STOCK_ROWS = (By.CSS_SELECTOR, ".product-row[data-status='Low stock']")

    def load(self):
        self.open(URLS["inventory"])

    def is_loaded(self):
        return self.is_displayed(self.PAGE_TITLE)

    def add_new_item(self, name, sku=None, quantity="10", price="100"):
        unique_name = f"{name} {int(time.time())}"
        self.click(self.ADD_ITEM_BUTTON)
        self.type_text(self.ITEM_NAME_INPUT, unique_name)
        self.select_dropdown_by_value(self.CATEGORY_SELECT, "3")
        self.type_text(self.COST_PRICE_INPUT, "50")
        self.type_text(self.SELLING_PRICE_INPUT, price)
        self.type_text(self.STOCK_INPUT, quantity)
        self.click(self.SAVE_BUTTON)
        self.wait_for_invisibility(self.ADD_PRODUCT_MODAL)
        return unique_name

    def search_item(self, keyword):
        self.type_text(self.SEARCH_INPUT, keyword)

    def get_item_count(self):
        return self.element_count(self.ITEM_ROWS)

    def is_success_message_displayed(self):
        modal = self.driver.find_element(*self.ADD_PRODUCT_MODAL)
        return "hidden" in (modal.get_attribute("class") or "")

    def get_low_stock_count(self):
        return self.element_count(self.LOW_STOCK_ROWS)
