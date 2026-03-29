import os
import pytest
from playwright.sync_api import sync_playwright, Browser, BrowserContext, Page
from utils.config import HEADLESS, SLOW_MO_MS, SCREENSHOT_DIR, REPORT_DIR


# ------------------------------------------------------------------ #
#  Pytest hooks                                                        #
# ------------------------------------------------------------------ #

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Attach failure metadata so conftest fixtures can detect failures."""
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)


# ------------------------------------------------------------------ #
#  Session-scoped browser (shared across all workers)                  #
# ------------------------------------------------------------------ #

@pytest.fixture(scope="session")
def browser_instance():
    with sync_playwright() as pw:
        browser: Browser = pw.chromium.launch(
            headless=HEADLESS,
            slow_mo=SLOW_MO_MS,
        )
        yield browser
        browser.close()


# ------------------------------------------------------------------ #
#  Function-scoped context + page (fresh state per test)              #
# ------------------------------------------------------------------ #

@pytest.fixture
def context(browser_instance):
    ctx: BrowserContext = browser_instance.new_context(
        viewport={"width": 1280, "height": 800},
        record_video_dir=None,          # flip to "reports/videos" to capture
    )
    yield ctx
    ctx.close()


@pytest.fixture
def page(context) -> Page:
    p: Page = context.new_page()
    yield p
    p.close()


# ------------------------------------------------------------------ #
#  Auto screenshot on test failure                                     #
# ------------------------------------------------------------------ #

@pytest.fixture(autouse=True)
def screenshot_on_failure(page: Page, request):
    yield
    # rep_call is set after the test body runs
    if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
        os.makedirs(SCREENSHOT_DIR, exist_ok=True)
        from datetime import datetime
        ts   = datetime.now().strftime("%Y%m%d_%H%M%S")
        path = os.path.join(SCREENSHOT_DIR, f"FAIL_{request.node.name}_{ts}.png")
        page.screenshot(path=path, full_page=True)
        print(f"\n[SCREENSHOT] {path}")