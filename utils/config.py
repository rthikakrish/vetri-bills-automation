BASE_URL = "https://vetribill.pythonanywhere.com"

URLS = {
    "login": f"{BASE_URL}/",
    "dashboard": f"{BASE_URL}/dashboard/",
    "billing": f"{BASE_URL}/billing/",
    "inventory": f"{BASE_URL}/inventory/",
    "invoices": f"{BASE_URL}/invoices/",
    "sales_reports": f"{BASE_URL}/reports/sales/",
    "settings": f"{BASE_URL}/settings/",
}

IMPLICIT_WAIT = 5
EXPLICIT_WAIT = 10
BROWSER = "chrome"
HEADLESS = False
