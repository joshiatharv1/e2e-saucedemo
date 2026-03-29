import os
from datetime import datetime
from playwright.sync_api import Page
from utils.config import SCREENSHOT_DIR


def take_screenshot(page: Page, name: str) -> str:
    """Save a timestamped screenshot and return its path."""
    os.makedirs(SCREENSHOT_DIR, exist_ok=True)
    ts   = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = os.path.join(SCREENSHOT_DIR, f"{name}_{ts}.png")
    page.screenshot(path=path, full_page=True)
    return path


def attach_screenshot_on_failure(page: Page, request) -> None:
    """Call inside a test to capture a screenshot when the test fails."""
    yield
    if request.node.rep_call.failed:
        take_screenshot(page, request.node.name)
