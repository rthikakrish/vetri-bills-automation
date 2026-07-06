from pages.sales_reports_page import SalesReportsPage
from utils.test_data import SalesReportData


class TestSalesReports:

    def test_sales_reports_page_loads(self, logged_in_driver):
        reports_page = SalesReportsPage(logged_in_driver)
        reports_page.load()
        assert reports_page.is_loaded()

    def test_filter_by_date_range(self, logged_in_driver):
        reports_page = SalesReportsPage(logged_in_driver)
        reports_page.load()
        reports_page.filter_by_date_range(
            SalesReportData.START_DATE, SalesReportData.END_DATE
        )
        assert reports_page.get_report_row_count() >= 0

    def test_total_sales_value_displayed(self, logged_in_driver):
        reports_page = SalesReportsPage(logged_in_driver)
        reports_page.load()
        total = reports_page.get_total_sales_value()
        assert total is not None and total != ""

    def test_sales_chart_displayed(self, logged_in_driver):
        reports_page = SalesReportsPage(logged_in_driver)
        reports_page.load()
        assert reports_page.is_chart_displayed()
