from pages.billing_page import BillingPage
from utils.test_data import BillingData


class TestBilling:

    def test_billing_page_loads(self, logged_in_driver):
        billing_page = BillingPage(logged_in_driver)
        billing_page.load()
        assert billing_page.is_loaded()

    def test_add_billing_item(self, logged_in_driver):
        billing_page = BillingPage(logged_in_driver)
        billing_page.load()
        billing_page.enter_customer_name(BillingData.CUSTOMER_NAME)
        billing_page.add_billing_item(
            BillingData.ITEM_NAME,
            BillingData.QUANTITY,
            BillingData.UNIT_PRICE,
            BillingData.DISCOUNT,
        )
        assert billing_page.get_bill_items_count() > 0

    def test_generate_bill(self, logged_in_driver):
        billing_page = BillingPage(logged_in_driver)
        billing_page.load()
        billing_page.enter_customer_name(BillingData.CUSTOMER_NAME)
        billing_page.add_billing_item(
            BillingData.ITEM_NAME,
            BillingData.QUANTITY,
            BillingData.UNIT_PRICE,
            BillingData.DISCOUNT,
        )
        billing_page.enter_customer_phone(BillingData.CUSTOMER_PHONE)
        billing_page.generate_bill()
        assert billing_page.is_success_message_displayed()

    def test_total_amount_calculation(self, logged_in_driver):
        billing_page = BillingPage(logged_in_driver)
        billing_page.load()
        billing_page.enter_customer_name(BillingData.CUSTOMER_NAME)
        billing_page.add_billing_item(
            BillingData.ITEM_NAME,
            BillingData.QUANTITY,
            BillingData.UNIT_PRICE,
            BillingData.DISCOUNT,
        )
        total = billing_page.get_total_amount()
        assert total is not None and total != ""
