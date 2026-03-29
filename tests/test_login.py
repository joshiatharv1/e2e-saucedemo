import pytest
from pages.login_page    import LoginPage
from pages.inventory_page import InventoryPage
from utils.config import VALID_USER, LOCKED_USER, PASSWORD


class TestLogin:

    def test_valid_login(self, page):
        """Standard user should land on the inventory page."""
        login = LoginPage(page).open()
        login.login(VALID_USER, PASSWORD)

        inventory = InventoryPage(page)
        assert inventory.is_loaded(), "Inventory page did not load after login"
        assert inventory.get_page_title() == "Products"

    def test_invalid_password(self, page):
        """Wrong password should show an error message."""
        login = LoginPage(page).open()
        login.login(VALID_USER, "wrong_password")

        err = login.get_error_message()
        assert "Username and password do not match" in err

    def test_invalid_username(self, page):
        """Non-existent user should show an error message."""
        login = LoginPage(page).open()
        login.login("ghost_user", PASSWORD)

        err = login.get_error_message()
        assert "Username and password do not match" in err

    def test_locked_out_user(self, page):
        """Locked-out user should see a specific error."""
        login = LoginPage(page).open()
        login.login(LOCKED_USER, PASSWORD)

        err = login.get_error_message()
        assert "locked out" in err.lower()

    def test_empty_credentials(self, page):
        """Submitting empty form should prompt for username."""
        login = LoginPage(page).open()
        login.click_login()

        err = login.get_error_message()
        assert "Username is required" in err

    def test_empty_password(self, page):
        """Username only should prompt for password."""
        login = LoginPage(page).open()
        login.enter_username(VALID_USER).click_login()

        err = login.get_error_message()
        assert "Password is required" in err

    def test_logout(self, page):
        """After logout the user should be back on the login page."""
        login = LoginPage(page).open()
        login.login(VALID_USER, PASSWORD)

        InventoryPage(page).logout()

        assert LoginPage(page).is_on_login_page(), "Not on login page after logout"

