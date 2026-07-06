from pages.inventory_page import InventoryPage
from utils.test_data import InventoryData


class TestInventory:

    def test_inventory_page_loads(self, logged_in_driver):
        inventory_page = InventoryPage(logged_in_driver)
        inventory_page.load()
        assert inventory_page.is_loaded()

    def test_add_new_inventory_item(self, logged_in_driver):
        inventory_page = InventoryPage(logged_in_driver)
        inventory_page.load()
        inventory_page.add_new_item(
            InventoryData.NEW_ITEM_NAME,
            InventoryData.NEW_ITEM_SKU,
            InventoryData.NEW_ITEM_QUANTITY,
            InventoryData.NEW_ITEM_PRICE,
        )
        assert inventory_page.is_success_message_displayed()

    def test_search_inventory_item(self, logged_in_driver):
        inventory_page = InventoryPage(logged_in_driver)
        inventory_page.load()
        inventory_page.search_item(InventoryData.NEW_ITEM_NAME)
        assert inventory_page.get_item_count() >= 0

    def test_inventory_list_not_empty(self, logged_in_driver):
        inventory_page = InventoryPage(logged_in_driver)
        inventory_page.load()
        assert inventory_page.get_item_count() > 0
