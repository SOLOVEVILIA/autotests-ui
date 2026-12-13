from playwright.sync_api import Locator, expect
import allure

from elements.base_element import BaseElement


class Input(BaseElement):
    @property
    def type_of(self) -> str:  # Переопределяем свойство type_of
        return "input"

    # Переопределяем локатор
    # В методе get_locator для Input и Textarea шаги не добавляются, потому что они уже добавлены в родительском классе BaseElement. Это помогает избежать избыточного дублирования шагов.
    def get_locator(self, nth: int = 0, **kwargs) -> Locator:
        # Добавили аргумент nth и передаем его в get_locator
        return super().get_locator(nth, **kwargs).locator('input')

    def fill(self, value: str, nth: int = 0, **kwargs):
        with allure.step(f'Fill {self.type_of} "{self.name}" to value "{value}"'):
            # Добавили аргумент nth и передаем его в get_locator
            locator = self.get_locator(nth, **kwargs)
            locator.fill(value)

    def check_have_value(self, value: str, nth: int = 0, **kwargs):
        with allure.step(f'Fill {self.type_of} "{self.name}" to value "{value}"'):
            # Добавили аргумент nth и передаем его в get_locator
            locator = self.get_locator(nth, **kwargs)
            expect(locator).to_have_value(value)