class LoginData:
    VALID_USERNAME = "admin"
    VALID_PASSWORD = "Admin@123456"
    INVALID_USERNAME = "invalid_user"
    INVALID_PASSWORD = "wrong_pass"
    BLANK = ""


class BillingData:
    CUSTOMER_NAME = "Test Customer"
    CUSTOMER_PHONE = "9876543210"
    ITEM_NAME = "Rice"
    QUANTITY = "2"
    UNIT_PRICE = "150"
    DISCOUNT = "10"


class InventoryData:
    NEW_ITEM_NAME = "Auto Test Item"
    NEW_ITEM_SKU = "SKU-TEST-001"
    NEW_ITEM_QUANTITY = "50"
    NEW_ITEM_PRICE = "200"
    UPDATED_QUANTITY = "75"


class InvoiceData:
    INVOICE_SEARCH_ID = "VBs-2026"
    CUSTOMER_NAME = "Priya"


class SalesReportData:
    START_DATE = "2026-06-01"
    END_DATE = "2026-06-30"


class SettingsData:
    UPDATED_COMPANY_NAME = "VetriBill Test Co."
    UPDATED_EMAIL = "test@example.com"
    UPDATED_PHONE = "9999999999"
