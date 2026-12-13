from typing import Pattern
import allure

from components.base_component import BaseComponent
from elements.icon import Icon
from elements.text import Text
from elements.button import Button

from playwright.sync_api import Page


class SidebarListItemComponent(BaseComponent):
    def __init__(self, page: Page, identifier: str):
        super().__init__(page)

        self.icon = Icon(page, f"{identifier}-drawer-list-item-icon", "Sidebar item icon")
        self.title = Text(page, f"{identifier}-drawer-list-item-title-text", "Sidebar item title")
        self.button = Button(page, f"{identifier}-drawer-list-item-button", "Sidebar item button")

    @allure.step('Check visible "{title}" sidebar list item')
    def check_visible(self, title: str):
        self.icon.check_visible()

        self.title.check_visible()
        self.title.check_have_text(title)

        self.button.check_visible()

    # Для метода navigate в компоненте SidebarListItemComponent мы не добавляли allure.step. В этом нет необходимости, так как внутри компонента мы не знаем точно, как он будет называться или как использоваться внутри Sidebar.
    # По этой причине мы добавляем более конкретную информацию на уровень SidebarComponent, где используется метод navigate. Это гарантирует, что шаги в отчете будут отображаться четко и корректно.
    def navigate(self, expected_url: Pattern[str]):
        self.button.click()
        self.check_current_url(expected_url)