from playwright.sync_api import Page
import allure

from components.base_component import BaseComponent
from elements.input import Input


class LoginFormComponent(BaseComponent):
    def __init__(self, page: Page):
        super().__init__(page) # Вызываем super, чтобы вызвать init родительского класса

        # Описываем атрибуты класса / элементы на странице
        self.email_input = Input(page, "login-form-email-input", "Email")
        self.password_input = Input(page, "login-form-password-input", "Password")

    # Метод заполнения форм с проверкой полей
    @allure.step("Fill login form")
    def fill(self, email: str, password: str):
        self.email_input.fill(email)
        self.email_input.check_have_value(email)

        self.password_input.fill(password)
        self.password_input.check_have_value(password)

    # Проверка алерта при невалидных данных
    @allure.step("Check visible login form")
    def check_visible(self, email: str, password: str):
        self.email_input.check_visible()
        self.email_input.check_have_value(email)

        self.password_input.check_visible()
        self.password_input.check_have_value(password)
