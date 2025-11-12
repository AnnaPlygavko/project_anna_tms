import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

url = "https://practicetestautomation.com/practice-test-login/"


@pytest.fixture(scope="session")
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


def test_login_page_loads(driver):
    "Проверяем, что страница открывается и содержит нужные элементы"
    driver.get(url)

    # Проверяем заголовок страницы
    title = driver.title
    assert "Test Login | Practice Test Automation" in title, "Заголовок страницы не соответствует ожидаемому"
    print(f"Заголовок страницы: {title}")

    # Проверяем наличие поля для ввода с именем Username
    username_field = driver.find_element(By.ID, "username")
    assert username_field.is_displayed(), "Поле username не найдено"
    print("Поле username найдено")

    # Проверяем наличие кнопки Submit
    button = driver.find_element(By.ID, "submit")
    assert button.is_displayed(), " Кнопка Submit не найдена"
    print("Кнопка Submit найдена")


# Test case 1: Positive LogIn test
def test_positive(driver):
    driver.get(url)

    # Вводим логин и пароль
    username_field = driver.find_element(By.ID, "username")
    password_field = driver.find_element(By.ID, "password")
    submit_button = driver.find_element(By.ID, "submit")

    username_field.send_keys("student")
    password_field.send_keys("Password123")
    submit_button.click()

    # Корректное содержание  URL
    WebDriverWait(driver, 10).until(EC.url_contains("logged-in-successfully"))
    expected = "practicetestautomation.com/logged-in-successfully/"
    assert expected in driver.current_url, f"URL неверный: {driver.current_url}"
    # Оператор in проверяет, присутствует ли подстрока в строке. Возвр-т T или F

    # Содержится ли определенный текст на странице
    body_text = driver.find_element(By.TAG_NAME, "body").text.lower()
    assert "congratulations" in body_text or "successfully logged in" in body_text, "Не найдено"

    # Наличие кнопки Log out
    locator = (By.LINK_TEXT, "Log out")
    logout_button = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(locator))
    assert logout_button.is_displayed(), "Кнопка Log out не отображается"


# Test case 2: Negative username test
def test_negative(driver):
    driver.get(url)

    # Вводим логин и пароль
    username_field = driver.find_element(By.ID, "username")
    password_field = driver.find_element(By.ID, "password")
    submit_button = driver.find_element(By.ID, "submit")

    username_field.send_keys("incorrectUser")
    password_field.send_keys("Password123")
    submit_button.click()

    # Корректное содержание  сообщения об ошибке
    error = driver.find_element(By.XPATH, "//*[contains(text(),'Your username is invalid!')]")
    assert "Your username is invalid!" in error.text

    # Test case 3: Negative password test
    # Вводим логин и пароль
    username_field = driver.find_element(By.ID, "username")
    password_field = driver.find_element(By.ID, "password")
    submit_button = driver.find_element(By.ID, "submit")

    username_field.send_keys("student")
    password_field.send_keys("incorrectPassword")
    submit_button.click()

    # Корректное содержание  сообщения об ошибке
    error = driver.find_element(By.XPATH, "//*[contains(text(),'Your password is invalid!')]")
    assert "Your password is invalid!" in error.text


# pip install requests
# pytest ./test/test_homework21.py
