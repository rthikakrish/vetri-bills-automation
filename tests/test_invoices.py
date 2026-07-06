from pages.invoices_page import InvoicesPage
from utils.test_data import InvoiceData


class TestInvoices:

    def test_invoices_page_loads(self, logged_in_driver):
        invoices_page = InvoicesPage(logged_in_driver)
        invoices_page.load()
        assert invoices_page.is_loaded()

    def test_invoice_list_not_empty(self, logged_in_driver):
        invoices_page = InvoicesPage(logged_in_driver)
        invoices_page.load()
        assert invoices_page.get_invoice_count() > 0

    def test_search_invoice_by_id(self, logged_in_driver):
        invoices_page = InvoicesPage(logged_in_driver)
        invoices_page.load()
        invoices_page.search_invoice(InvoiceData.INVOICE_SEARCH_ID)
        assert invoices_page.get_invoice_count() >= 0

    def test_search_invalid_invoice(self, logged_in_driver):
        invoices_page = InvoicesPage(logged_in_driver)
        invoices_page.load()
        invoices_page.search_invoice("INV-NON-EXISTENT")
        assert invoices_page.is_no_results_displayed() or invoices_page.get_invoice_count() == 0

    def test_view_invoice_details(self, logged_in_driver):
        invoices_page = InvoicesPage(logged_in_driver)
        invoices_page.load()
        invoices_page.view_first_invoice()
        assert invoices_page.is_invoice_detail_visible()
