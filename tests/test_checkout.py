import pytest
from pages.login_page     import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page      import CartPage
from pages.checkout_page  import CheckoutPage
from utils.config import VALID_USER, PASSWORD


@pytest.fixture(autouse=True)
def logged_in(page):
    """Every test in this module starts already logged in."""
    LoginPage(page).open().login(VALID_USER, PASSWORD)
    InventoryPage(page).is_loaded()


class TestCart:

    def test_add_single_item(self, page):
        """Adding one item should show badge count of 1."""
        inv = InventoryPage(page)
        inv.add_item_to_cart(0)
        assert inv.get_cart_count() == 1

    def test_add_multiple_items(self, page):
        """Adding three items should show badge count of 3."""
        inv = InventoryPage(page)
        for i in range(3):
            inv.add_item_to_cart(i)
        assert inv.get_cart_count() == 3

    def test_cart_shows_correct_items(self, page):
        """Cart should list exactly the items that were added."""
        inv = InventoryPage(page)
        product_names = inv.get_all_product_names()
        target_name   = product_names[0]
        inv.add_item_by_name(target_name)
        inv.go_to_cart()

        cart = CartPage(page)
        assert cart.is_loaded()
        assert cart.get_item_count() == 1
        assert target_name in cart.get_item_names()

    def test_remove_item_from_cart(self, page):
        """Removing an item from the cart should leave it empty."""
        inv = InventoryPage(page)
        inv.add_item_to_cart(0)
        inv.go_to_cart()

        cart = CartPage(page)
        cart.remove_first_item()
        assert cart.get_item_count() == 0

    def test_sort_by_price_low_to_high(self, page):
        """Products sorted low→high should have ascending prices."""
        inv    = InventoryPage(page)
        prices = inv.sort_products("lohi").get_all_product_prices()
        assert prices == sorted(prices), "Prices are not in ascending order"

    def test_sort_by_name_z_to_a(self, page):
        """Products sorted Z→A should be in descending alphabetical order."""
        inv   = InventoryPage(page)
        names = inv.sort_products("za").get_all_product_names()
        assert names == sorted(names, reverse=True), "Names are not in Z→A order"


class TestCheckout:

    def _add_item_and_go_to_checkout(self, page):
        inv = InventoryPage(page)
        inv.add_item_to_cart(0)
        inv.go_to_cart()
        CartPage(page).proceed_to_checkout()
        return CheckoutPage(page)

    def test_full_checkout_flow(self, page):
        """Happy path: add item → cart → checkout → complete."""
        checkout = self._add_item_and_go_to_checkout(page)
        checkout.fill_info("Jane", "Doe", "90210").click_continue()
        checkout.click_finish()
        assert checkout.get_success_header() == "Thank you for your order!"

    def test_checkout_missing_first_name(self, page):
        """Omitting first name should surface a validation error."""
        checkout = self._add_item_and_go_to_checkout(page)
        checkout.fill_info("", "Doe", "90210").click_continue()
        assert "First Name is required" in checkout.get_error()

    def test_checkout_missing_last_name(self, page):
        """Omitting last name should surface a validation error."""
        checkout = self._add_item_and_go_to_checkout(page)
        checkout.fill_info("Jane", "", "90210").click_continue()
        assert "Last Name is required" in checkout.get_error()

    def test_checkout_missing_postal_code(self, page):
        """Omitting postal code should surface a validation error."""
        checkout = self._add_item_and_go_to_checkout(page)
        checkout.fill_info("Jane", "Doe", "").click_continue()
        assert "Postal Code is required" in checkout.get_error()

    def test_order_total_includes_tax(self, page):
        """Overview total must be higher than the item subtotal (tax applied)."""
        checkout = self._add_item_and_go_to_checkout(page)
        checkout.fill_info("Jane", "Doe", "90210").click_continue()

        subtotal = float(checkout.get_item_total().split("$")[1])
        total    = float(checkout.get_order_total().split("$")[1])
        assert total > subtotal, "Total should be greater than subtotal (tax)"

    def test_back_to_products_after_order(self, page):
        """'Back Home' after purchase should return to inventory."""
        checkout = self._add_item_and_go_to_checkout(page)
        checkout.fill_info("Jane", "Doe", "90210").click_continue()
        checkout.click_finish()
        checkout.back_to_home()
        assert InventoryPage(page).is_loaded()
