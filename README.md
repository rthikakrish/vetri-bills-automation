# VetriBill - Selenium + Python POM Automation Framework

Automation suite for **VetriBill** (billing web application) built using
Selenium WebDriver, Python, the Page Object Model (POM) design pattern, and pytest.

**Application under test:** https://vetribill.pythonanywhere.com/

## Project Structure

```
VetriBill_Automation/
├── pages/                  # Page Object classes (one per module)
│   ├── base_page.py        # Shared actions + explicit waits
│   ├── login_page.py
│   ├── dashboard_page.py
│   ├── billing_page.py
│   ├── inventory_page.py
│   ├── invoices_page.py
│   ├── sales_reports_page.py
│   └── settings_page.py
│
├── tests/                  # Test cases (pytest)
│   ├── conftest.py         # Fixtures: driver, logged_in_driver
│   ├── test_login.py
│   ├── test_dashboard.py
│   ├── test_billing.py
│   ├── test_inventory.py
│   ├── test_invoices.py
│   ├── test_sales_reports.py
│   └── test_settings.py
│
├── utils/
│   ├── config.py            # Base URL, module URLs, wait times
│   ├── test_data.py         # Centralized test data per module
│   └── driver_factory.py    # WebDriver setup (Chrome)
│
├── reports/                 # pytest-html reports generated here
├── requirements.txt
├── pytest.ini
└── README.md
```

## Setup

1. Create a virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate      # Windows: venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running Tests

Run the full suite:
```bash
pytest
```

Run a specific module's tests:
```bash
pytest tests/test_billing.py
```

Run a specific test:
```bash
pytest tests/test_login.py::TestLogin::test_valid_login
```

An HTML report is generated at `reports/report.html` after every run.

## Notes on Locators

Many locators in the page classes (e.g. `error-message`, `add-item-btn`,
`sales-chart`) are **placeholders** based on common naming conventions.
Before running tests against the live site, inspect the actual DOM
(via browser dev tools) for each page and update the locators in the
corresponding `pages/*.py` file to match the real `id`, `name`, or `class`
attributes.

## Design Conventions

- **Framework:** Selenium only (no Playwright) for Python-based projects.
- **Pattern:** Page Object Model (POM), with a shared `BasePage` providing
  explicit-wait-based actions (`click`, `type_text`, `is_displayed`, etc.).
- **Test data:** Centralized in `utils/test_data.py`, grouped by module.
- **Runner:** pytest, using fixtures in `conftest.py` for driver setup/teardown
  and pre-authenticated sessions (`logged_in_driver`).
- **Reporting:** pytest-html, self-contained single-file reports.

## Modules Covered

| Module         | URL                                                     |
|----------------|----------------------------------------------------------|
| Login          | https://vetribill.pythonanywhere.com/                    |
| Dashboard      | https://vetribill.pythonanywhere.com/dashboard/           |
| Billing        | https://vetribill.pythonanywhere.com/billing/              |
| Inventory      | https://vetribill.pythonanywhere.com/inventory/            |
| Invoices       | https://vetribill.pythonanywhere.com/invoices/              |
| Sales Reports  | https://vetribill.pythonanywhere.com/reports/sales/          |
| Settings       | https://vetribill.pythonanywhere.com/settings/               |
