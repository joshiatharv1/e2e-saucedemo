from playwright.sync_api import Page
from pages.base_page import BasePage


class CartPage(BasePage):
    TITLE           = ".title"
    CART_ITEMS      = ".cart_item"
    CHECKOUT_BUTTON = "[data-test='checkout']"
    CONTINUE_BTN    = "[data-test='continue-shopping']"
    ITEM_NAME       = ".inventory_item_name"
    ITEM_PRICE      = ".inventory_item_price"
    REMOVE_BTN      = "button[data-test^='remove']"

    def __init__(self, page: Page):
        super().__init__(page)

    def is_loaded(self) -> bool:
        return self.is_visible(self.TITLE)

    def get_item_count(self) -> int:
        return self.page.locator(self.CART_ITEMS).count()

    def get_item_names(self) -> list[str]:
        return [el.text_content().strip() for el in self.page.locator(self.ITEM_NAME).all()]

    def proceed_to_checkout(self) -> None:
        self.page.click(self.CHECKOUT_BUTTON)

    def remove_first_item(self) -> "CartPage":
        self.page.locator(self.REMOVE_BTN).first.click()
        return self
