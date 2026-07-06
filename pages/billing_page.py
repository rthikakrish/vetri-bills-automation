from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from pages.base_page import BasePage
from utils.config import URLS


class BillingPage(BasePage):
    PAGE_TITLE = (By.XPATH, "//h2[contains(text(),'Billing')]")
    CUSTOMER_NAME_INPUT = (By.ID, "cust_name")
    CUSTOMER_PHONE_INPUT = (By.ID, "cust_phone")
    PRODUCT_SEARCH_INPUT = (By.ID, "productSearchInput")
    SEARCH_RESULTS = (By.CSS_SELECTOR, "#searchResults div.cursor-pointer")
    CART_ITEMS = (By.CSS_SELECTOR, "#cartItemsList > div")
    CART_EMPTY_STATE = (By.ID, "cartEmptyState")
    PROCEED_BUTTON = (By.XPATH, "//button[contains(@onclick,'submitInvoice')]")
    TOTAL_AMOUNT = (By.ID, "sum_total")

    def load(self):
        self.open(URLS["billing"])

    def is_loaded(self):
        return self.is_displayed(self.PAGE_TITLE)

    def enter_customer_name(self, name):
        self.type_text(self.CUSTOMER_NAME_INPUT, name)

    def enter_customer_phone(self, phone):
        self.type_text(self.CUSTOMER_PHONE_INPUT, phone)

    def add_billing_item(self, item_name, quantity=None, unit_price=None, discount=None):
        self.type_text(self.PRODUCT_SEARCH_INPUT, item_name)
        self.find_visible(self.SEARCH_RESULTS)
        self.click(self.SEARCH_RESULTS)

    def select_payment_mode(self, mode="Cash"):
        locator = (By.XPATH, f"//button[contains(@onclick,\"setPaymentMode('{mode}'\")]")
        btn = self.find_clickable(locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", btn)
        btn.click()

    def generate_bill(self):
        self.select_payment_mode("Cash")
        btn = self.find_clickable(self.PROCEED_BUTTON)
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", btn)
        btn.click()
        self._dismiss_alert_if_present()
        self._wait_for_cart_cleared()

    def _dismiss_alert_if_present(self):
        try:
            alert = self.wait.until(EC.alert_is_present())
            alert.accept()
        except TimeoutException:
            pass

    def _wait_for_cart_cleared(self):
        try:
            self.wait.until(lambda d: self.get_bill_items_count() == 0)
        except TimeoutException:
            pass

    def get_total_amount(self):
        return self.get_text(self.TOTAL_AMOUNT)

    def is_success_message_displayed(self):
        return self.get_bill_items_count() == 0

    def get_bill_items_count(self):
        cart_list = self.driver.find_element(By.ID, "cartItemsList")
        if "hidden" in (cart_list.get_attribute("class") or ""):
            return 0
        return len(cart_list.find_elements(By.CSS_SELECTOR, ":scope > div"))
