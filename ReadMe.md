# QA Playwright Framework

Production-grade E2E test automation framework built with Playwright, pytest & Python — featuring Page Object Model, parallel execution, screenshots on failure, HTML reports, and CI/CD via GitHub Actions. Tested against [SauceDemo](https://www.saucedemo.com).

---

## Stack

| Tool | Purpose |
|------|---------|
| Playwright | Browser automation |
| pytest | Test runner |
| pytest-xdist | Parallel execution (`-n auto`) |
| pytest-html | HTML reports |
| GitHub Actions | CI/CD pipeline |

---

## Quick Start

```bash
# 1. Create and activate virtual environment
python -m venv .venv
.venv\Scripts\Activate.ps1        # Windows
# source .venv/bin/activate        # macOS / Linux

# 2. Install dependencies
pip install -r requirements.txt
playwright install chromium

# 3. Run tests
pytest                             # all tests, parallel, with HTML report
pytest -m smoke                    # smoke subset only
pytest tests/test_login.py         # single file
$env:HEADLESS="false"; pytest      # headed mode — watch the browser (Windows)
HEADLESS=false pytest              # headed mode (macOS / Linux)
```

---

## Project Structure

```
qa-playwright-framework/
├── pages/
│   ├── base_page.py          # shared helpers
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/
│   ├── test_login.py         # 7 tests
│   └── test_checkout.py      # 11 tests
├── utils/
│   ├── config.py             # env-var driven config
│   └── helpers.py            # screenshot utility
├── reports/                  # generated — gitignored
│   └── screenshots/          # auto-captured on failure
├── conftest.py               # fixtures + failure screenshot hook
├── pytest.ini                # parallel + HTML report flags
├── requirements.txt
├── .gitignore
└── .github/
    └── workflows/
        └── ci.yml
```

---

## Test Coverage (18 tests)

### Login (7)
- Valid login → inventory loads
- Wrong password → error shown
- Unknown username → error shown
- Locked-out user → locked message
- Empty form submit → username required
- Username only → password required
- Logout → back on login page

### Cart (6)
- Add single item → badge = 1
- Add multiple items → badge = N
- Cart shows correct item names
- Remove item → cart empty
- Sort price low→high (ascending)
- Sort name Z→A (descending)

### Checkout (5)
- Full happy-path flow → "Thank you for your order!"
- Missing first name → validation error
- Missing last name → validation error
- Missing postal code → validation error
- Total > subtotal (tax is applied)

---

## Advanced Features

| Feature | Implementation |
|---------|---------------|
| Page Object Model | `pages/` — one class per page, method chaining |
| Parallel execution | `pytest-xdist` with `-n auto` in `pytest.ini` |
| Screenshots on failure | `autouse` fixture in `conftest.py` → `reports/screenshots/` |
| HTML reports | `pytest-html` with `--self-contained-html` |
| CI/CD pipeline | GitHub Actions on push, PR, and nightly cron |

---

## CI/CD

Every push to `main` or `develop` and every pull request triggers the full test suite. A nightly scheduled run at **06:00 UTC** catches regressions from upstream site changes. HTML reports and screenshots are uploaded as GitHub Actions artifacts with **14-day retention**.

---

## Environment Variables

All config is driven by environment variables — no hardcoded credentials.

| Variable | Default | Description |
|----------|---------|-------------|
| `BASE_URL` | `https://www.saucedemo.com` | Target site |
| `VALID_USER` | `standard_user` | Login username |
| `LOCKED_USER` | `locked_out_user` | Locked user for negative test |
| `PASSWORD` | `secret_sauce` | Login password |
| `HEADLESS` | `true` | Run browser headlessly |
| `SLOW_MO_MS` | `0` | Slow down actions (ms) — useful for debugging |