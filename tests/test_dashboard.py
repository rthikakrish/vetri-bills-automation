from pages.dashboard_page import DashboardPage


class TestDashboard:

    def test_dashboard_loads_after_login(self, logged_in_driver):
        dashboard_page = DashboardPage(logged_in_driver)
        assert dashboard_page.is_loaded()

    def test_navigate_to_billing(self, logged_in_driver):
        dashboard_page = DashboardPage(logged_in_driver)
        dashboard_page.go_to_billing()
        assert "billing" in dashboard_page.get_current_url()

    def test_navigate_to_inventory(self, logged_in_driver):
        dashboard_page = DashboardPage(logged_in_driver)
        dashboard_page.go_to_inventory()
        assert "inventory" in dashboard_page.get_current_url()

    def test_navigate_to_invoices(self, logged_in_driver):
        dashboard_page = DashboardPage(logged_in_driver)
        dashboard_page.go_to_invoices()
        assert "invoices" in dashboard_page.get_current_url()

    def test_navigate_to_sales_reports(self, logged_in_driver):
        dashboard_page = DashboardPage(logged_in_driver)
        dashboard_page.go_to_sales_reports()
        assert "reports" in dashboard_page.get_current_url()

    def test_navigate_to_settings(self, logged_in_driver):
        dashboard_page = DashboardPage(logged_in_driver)
        dashboard_page.go_to_settings()
        assert "settings" in dashboard_page.get_current_url()

    def test_summary_cards_displayed(self, logged_in_driver):
        dashboard_page = DashboardPage(logged_in_driver)
        assert dashboard_page.get_summary_card_count() > 0
