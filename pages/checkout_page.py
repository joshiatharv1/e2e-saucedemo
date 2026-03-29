from playwright.sync_api import Page
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    # Step 1
    FIRST_NAME   = "[data-test='firstName']"
    LAST_NAME    = "[data-test='lastName']"
    POSTAL_CODE  = "[data-test='postalCode']"
    CONTINUE_BTN = "[data-test='continue']"
    CANCEL_BTN   = "[data-test='cancel']"
    ERROR_MSG    = "[data-test='error']"

    # Step 2 (overview)
    FINISH_BTN   = "[data-test='finish']"
    ITEM_TOTAL   = ".summary_subtotal_label"
    TAX_LABEL    = ".summary_tax_label"
    TOTAL_LABEL  = ".summary_total_label"

    # Step 3 (complete)
    COMPLETE_HEADER = ".complete-header"
    COMPLETE_TEXT   = ".complete-text"
    BACK_HOME_BTN   = "[data-test='back-to-products']"

    def __init__(self, page: Page):
        super().__init__(page)

    # ---- Step 1: Information ----
    def fill_info(self, first: str, last: str, postal: str) -> "CheckoutPage":
        self.page.fill(self.FIRST_NAME,  first)
        self.page.fill(self.LAST_NAME,   last)
        self.page.fill(self.POSTAL_CODE, postal)
        return self

    def click_continue(self) -> "CheckoutPage":
        self.page.click(self.CONTINUE_BTN)
        return self

    def get_error(self) -> str:
        self.page.wait_for_selector(self.ERROR_MSG)
        return self.page.text_content(self.ERROR_MSG).strip()

    # ---- Step 2: Overview ----
    def get_item_total(self) -> str:
        return self.page.text_content(self.ITEM_TOTAL).strip()

    def get_order_total(self) -> str:
        return self.page.text_content(self.TOTAL_LABEL).strip()

    def click_finish(self) -> "CheckoutPage":
        self.page.click(self.FINISH_BTN)
        return self

    # ---- Step 3: Complete ----
    def get_success_header(self) -> str:
        self.page.wait_for_selector(self.COMPLETE_HEADER)
        return self.page.text_content(self.COMPLETE_HEADER).strip()

    def back_to_home(self) -> None:
        self.page.click(self.BACK_HOME_BTN)
