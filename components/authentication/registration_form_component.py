from components.base_component import BaseComponent
from playwright.sync_api import Page, expect
from elements.input import Input
from elements.button import Button


class RegistrationFormComponent(BaseComponent):
    def __init__(self, page: Page):
        super().__init__(page)
        # Описываем атрибуты класса / элементы на странице
        self.email_input = Input(page, "registration-form-email-input", "Email")
        self.username_input = Input(page, "registration-form-username-input", "Username")
        self.password_input = Input(page, "registration-form-password-input", "Password")
        self.registration_button = Button(page, "registration-page-registration-button", "Registration button")

    # Метод заполнения форм с проверкой полей на странице регистрации
    def fill(self, email: str, username: str, password: str):
        self.email_input.fill(email)
        self.email_input.check_have_value(email)

        self.username_input.fill(username)
        self.username_input.check_have_value(username)

        self.password_input.fill(password)
        self.password_input.check_have_value(password)

    # Метод проверки видимости полей и наличия значений
    def click_visible(self, email: str, username: str, password: str):
        self.email_input.check_visible()
        self.email_input.check_have_value(email)

        self.username_input.check_visible()
        self.username_input.check_have_value(username)

        self.password_input.check_visible()
        self.password_input.check_have_value(password)

        self.registration_button.check_visible()