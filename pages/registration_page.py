from pages.base_page import BasePage
from playwright.sync_api import Page, expect

from components.authentication.registration_form_component import RegistrationFormComponent
from elements.link import Link
from elements.button import Button


class RegistrationPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page) # Вызываем super, чтобы вызвать init родительского класса

        self.registration_form = RegistrationFormComponent(page)
        self.login_link = Link(page, "registration-page-login-link", "Login link")

    def click_login_link(self):
        self.login_link.click()