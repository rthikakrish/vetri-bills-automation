from pages.settings_page import SettingsPage
from utils.test_data import SettingsData


class TestSettings:

    def test_settings_page_loads(self, logged_in_driver):
        settings_page = SettingsPage(logged_in_driver)
        settings_page.load()
        assert settings_page.is_loaded()

    def test_update_company_details(self, logged_in_driver):
        settings_page = SettingsPage(logged_in_driver)
        settings_page.load()
        settings_page.update_company_details(
            SettingsData.UPDATED_COMPANY_NAME,
            SettingsData.UPDATED_EMAIL,
            SettingsData.UPDATED_PHONE,
        )
        assert settings_page.get_shop_name() == SettingsData.UPDATED_COMPANY_NAME
