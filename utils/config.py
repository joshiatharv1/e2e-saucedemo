import os
BASE_URL      = os.getenv("BASE_URL",      "https://www.saucedemo.com")
VALID_USER    = os.getenv("VALID_USER",    "standard_user")
LOCKED_USER   = os.getenv("LOCKED_USER",  "locked_out_user")
PASSWORD      = os.getenv("PASSWORD",      "secret_sauce")
HEADLESS      = os.getenv("HEADLESS",      "true").lower() == "true"
SLOW_MO_MS    = int(os.getenv("SLOW_MO_MS", "0"))
SCREENSHOT_DIR = "reports/screenshots"
REPORT_DIR    = "reports"
