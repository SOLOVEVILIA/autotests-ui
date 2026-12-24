from elements.base_element import BaseElement


class Image(BaseElement):
    # Для компонентов, таких как Icon, Text, Link и Image, достаточно переопределить свойство type_of, и все остальные методы будут автоматически наследовать правильные шаги в отчетах Allure.
    @property
    def type_of(self) -> str:
        return "image"