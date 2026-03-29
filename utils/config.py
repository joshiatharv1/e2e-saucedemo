import os
BASE_URL      = os.getenv("BASE_URL")      or "https://www.saucedemo.com"
VALID_USER    = os.getenv("VALID_USER")    or "standard_user"
LOCKED_USER   = os.getenv("LOCKED_USER")  or "locked_out_user"
PASSWORD      = os.getenv("PASSWORD")      or "secret_sauce"
HEADLESS      = (os.getenv("HEADLESS")     or "true").lower() == "true"
SLOW_MO_MS    = int(os.getenv("SLOW_MO_MS") or "0")
SCREENSHOT_DIR = "reports/screenshots"
REPORT_DIR    = "reports"
