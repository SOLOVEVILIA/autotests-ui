import allure


# Через контекстный менеджер
def test_feature():
    with allure.step("Opening browser"):
        ...  # Тут код открытия браузера

    with allure.step("Creating course"):
        ...  # Тут код создания курса

    with allure.step("Closing browser"):
        ...  # Тут код закрытия браузера

# Через декорактор
@allure.step("Opening browser")
def open_browser():
    ...

@allure.step("Creating course")
def create_course(title: str):
    with allure.step(f"Creating course with title {title}"):
        ...

@allure.step("Closing browser")
def close_browser():
    ...

def test_feature_decorator():
    open_browser()
    create_course(title='test_title')
    create_course(title='Locust')
    create_course(title='Playwright')
    close_browser()

# Декоратор + контекстный менеджер = вложенный шаг
@allure.step("Opening browser")
def open_browser_mix():
    with allure.step("Get browser"):
        ...

    with allure.step("Start browser"):
        ...


def test_feature_mix():
    open_browser_mix()

# Использование шаблонов в шагах
@allure.step("Creating course with title '{title_from_decorator}'")
def create_course(title_from_decorator: str):
    pass

def test_feature_template():
    create_course(title="Locust")
    create_course(title="Pytest")
    create_course(title="Python")
    create_course(title="Playwright")