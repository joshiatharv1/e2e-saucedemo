# # QA Playwright Framework
#
# Production-style automated testing framework for saucedemo.com.
#
# ## Stack
# | Tool | Purpose |
# |------|---------|
# | Playwright | Browser automation |
# | pytest | Test runner |
# | pytest-xdist | Parallel execution (`-n auto`) |
# | pytest-html | HTML reports |
# | GitHub Actions | CI pipeline |
#
# ## Quick Start
# ```bash
# pip install -r requirements.txt
# playwright install chromium
# pytest                        # all tests, parallel, with HTML report
# pytest -m smoke               # smoke subset only
# pytest tests/test_login.py    # single file
# HEADLESS=false pytest         # headed (watch the browser)
# ```
#
# ## Project Structure
# ```
# qa-playwright-framework/
# ├── pages/
# │   ├── base_page.py          # shared helpers
# │   ├── login_page.py
# │   ├── inventory_page.py
# │   ├── cart_page.py
# │   └── checkout_page.py
# ├── tests/
# │   ├── test_login.py         # 7 tests
# │   └── test_checkout.py      # 11 tests
# ├── utils/
# │   ├── config.py             # env-var driven config
# │   └── helpers.py            # screenshot utility
# ├── reports/                  # generated — gitignored
# │   └── screenshots/          # auto-captured on failure
# ├── conftest.py               # fixtures + failure screenshot hook
# ├── pytest.ini                # parallel + HTML report flags
# ├── requirements.txt
# └── .github/workflows/ci.yml
# ```
#
# ## Test Coverage (18 tests)
# ### Login (7)
# - valid login → inventory loads
# - wrong password → error shown
# - unknown username → error shown
# - locked-out user → locked message
# - empty form submit → username required
# - username only → password required
# - logout → back on login page
#
# ### Cart (6)
# - add single item → badge = 1
# - add multiple items → badge = N
# - cart shows correct item names
# - remove item → cart empty
# - sort price low→high (ascending)
# - sort name Z→A (descending)
#
# ### Checkout (5)
# - full happy-path flow → "Thank you for your order!"
# - missing first name → validation error
# - missing last name → validation error
# - missing postal code → validation error
# - total > subtotal (tax is applied)
# - back-to-products after purchase
#
# ## CI
# Every push to `main`/`develop` triggers the full suite.
# A nightly scheduled run at 06:00 UTC catches regressions
# from upstream site changes. Reports are uploaded as
# GitHub Actions artifacts (14-day retention).