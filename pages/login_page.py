from playwright.sync_api import Page
from pages.base_page import BasePage
from utils.config import BASE_URL


class LoginPage(BasePage):
    # Locators
    USERNAME_INPUT  = "#user-name"
    PASSWORD_INPUT  = "#password"
    LOGIN_BUTTON    = "#login-button"
    ERROR_MESSAGE   = "[data-test='error']"
    LOGO            = ".login_logo"

    def __init__(self, page: Page):
        super().__init__(page)

    def open(self) -> "LoginPage":
        self.navigate(BASE_URL)
        return self

    def enter_username(self, username: str) -> "LoginPage":
        self.page.fill(self.USERNAME_INPUT, username)
        return self

    def enter_password(self, password: str) -> "LoginPage":
        self.page.fill(self.PASSWORD_INPUT, password)
        return self

    def click_login(self) -> "LoginPage":
        self.page.click(self.LOGIN_BUTTON)
        return self

    def login(self, username: str, password: str) -> "LoginPage":
        return (
            self.enter_username(username)
                .enter_password(password)
                .click_login()
        )

    def get_error_message(self) -> str:
        self.page.wait_for_selector(self.ERROR_MESSAGE)
        return self.page.text_content(self.ERROR_MESSAGE).strip()

    def is_on_login_page(self) -> bool:
        return self.is_visible(self.LOGO)
