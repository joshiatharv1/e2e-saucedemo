from playwright.sync_api import Page
from pages.base_page import BasePage


class InventoryPage(BasePage):
    # Locators
    TITLE           = ".title"
    PRODUCT_ITEMS   = ".inventory_item"
    ADD_TO_CART_BTN = "button[data-test^='add-to-cart']"
    CART_BADGE      = ".shopping_cart_badge"
    CART_LINK       = ".shopping_cart_link"
    MENU_BUTTON     = "#react-burger-menu-btn"
    LOGOUT_LINK     = "#logout_sidebar_link"
    SORT_SELECT     = ".product_sort_container"

    def __init__(self, page: Page):
        super().__init__(page)

    def get_page_title(self) -> str:
        self.page.wait_for_selector(self.TITLE)
        return self.page.text_content(self.TITLE).strip()

    def is_loaded(self) -> bool:
        return self.is_visible(self.TITLE)

    def add_item_to_cart(self, index: int = 0) -> "InventoryPage":
        """Add an item by its position in the list (0-based)."""
        btns = self.page.locator(self.ADD_TO_CART_BTN)
        btns.nth(index).click()
        return self

    def add_item_by_name(self, name: str) -> "InventoryPage":
        """Add a specific product by its exact name."""
        slug = name.lower().replace(" ", "-")
        self.page.click(f"[data-test='add-to-cart-{slug}']")
        return self

    def get_cart_count(self) -> int:
        if not self.is_visible(self.CART_BADGE):
            return 0
        return int(self.page.text_content(self.CART_BADGE).strip())

    def go_to_cart(self) -> None:
        self.page.click(self.CART_LINK)

    def logout(self) -> None:
        self.page.click(self.MENU_BUTTON)
        self.page.wait_for_selector(self.LOGOUT_LINK)
        self.page.click(self.LOGOUT_LINK)

    def sort_products(self, option: str) -> "InventoryPage":
        """Options: 'az', 'za', 'lohi', 'hilo'"""
        self.page.select_option(self.SORT_SELECT, option)
        return self

    def get_all_product_names(self) -> list[str]:
        return [
            el.text_content().strip()
            for el in self.page.locator(".inventory_item_name").all()
        ]

    def get_all_product_prices(self) -> list[float]:
        return [
            float(el.text_content().strip().replace("$", ""))
            for el in self.page.locator(".inventory_item_price").all()
        ]
