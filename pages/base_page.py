from playwright.sync_api import Page


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def navigate(self, url: str) -> None:
        self.page.goto(url)

    def get_title(self) -> str:
        return self.page.title()

    def wait_for_url(self, pattern: str) -> None:
        self.page.wait_for_url(pattern)

    def is_visible(self, selector: str) -> bool:
        return self.page.is_visible(selector)
