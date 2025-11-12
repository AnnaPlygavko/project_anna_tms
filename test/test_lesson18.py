import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys


# Открываем сайт TMS
def open_site():
    driver = webdriver.Chrome()
    driver.get("https://teachmeskills.by")
    driver.maximize_window()
    return driver


# 1. Обычный клик
def test_click():
    driver = open_site()
    # находим элемент <a> c атрибутом href, в котором есть /kursy. Используем XPath contains — гибкий поиск.
    element = driver.find_element(By.XPATH, "//a[contains(@href, '/kursy')]")
    element.click()
    time.sleep(2)
    assert "kursy" in driver.current_url, "❌ Ошибка: переход по ссылке не сработал!"
    driver.quit()


# 2. Клик через JS
def test_click_js():
    driver = open_site()
    element = driver.find_element(By.XPATH, "//a[contains(@href, '/blog')]")
    driver.execute_script("arguments[0].click();", element)
    time.sleep(2)
    assert "blog" in driver.current_url, "❌ Ошибка: JS-клик не сработал!"
    driver.quit()


# 3. Клик мышкой (через ActionChains)
def test_click_mouse():
    driver = open_site()
    element = driver.find_element(By.XPATH, "//a[contains(@href, '/teachers')]")
    ActionChains(driver).move_to_element(element).click().perform()
    time.sleep(2)
    assert "teachers" in driver.current_url, "❌ Ошибка: клик мышью не сработал!"
    driver.quit()


# 4. Клик клавиатурой
def test_click_keyboard():
    driver = open_site()
    link = driver.find_element(By.TAG_NAME, "a")
    link.send_keys(Keys.ENTER)
    time.sleep(2)
    assert driver.current_url != "https://teachmeskills.by/", "❌ Ошибка: клик клавиатурой не изменил страницу!"
    driver.quit()


# 5. Ввод текста
def test_input_text():
    driver = open_site()
    field = driver.find_element(By.CSS_SELECTOR, "input[type='tel']")
    field.send_keys("(29) 895-56-70")
    time.sleep(1)
    value = field.get_attribute("value")
    assert value == "(29) 895-56-70", f"❌ Ошибка: номер не ввёлся! В поле: '{value}'"
    driver.quit()


# 6. Очистка текста
def test_clear_text():
    driver = open_site()
    field = driver.find_element(By.CSS_SELECTOR, "input[type='tel']")
    field.send_keys("(29) 895-56-70")
    field.clear()
    assert field.get_attribute("value") == "", "❌ Ошибка: поле не очистилось!"
    driver.quit()


# 7. Работа с вкладками
def test_tabs():
    driver = open_site()
    driver.execute_script("window.open('https://teachmeskills.by/kursy', '_blank');")
    time.sleep(1)
    tabs = driver.window_handles
    driver.switch_to.window(tabs[1])
    assert "kursy" in driver.current_url, "❌ Ошибка: вкладка не открылась!"
    driver.quit()


# 8. Работа с iFrame
def test_iframe():
    driver = open_site()
    frames = driver.find_elements(By.TAG_NAME, "iframe")
    assert len(frames) > 0, "❌ Ошибка: iframe не найден!"
    driver.switch_to.frame(frames[0])
    print("✅ Успешно переключились в iframe")
    driver.quit()


# Запуск всех тестов
if __name__ == "__main__":
    test_click()
    test_click_js()
    test_click_mouse()
    test_click_keyboard()
    test_input_text()
    test_clear_text()
    test_tabs()
    test_iframe()
