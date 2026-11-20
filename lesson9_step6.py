from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from math import log, sin

link = "http://suninjuly.github.io/redirect_accept.html"
def calc(x):
    return str(log(abs(12*sin(int(x)))))

try:
    browser = webdriver.Chrome()
    browser.get(link)

    button_elem = browser.find_element(By.CSS_SELECTOR, 'button[type="submit"]')
    button_elem.click()

    confirm = browser.switch_to.alert
    confirm.accept()

    x_elem = browser.find_element(By.CSS_SELECTOR, "#input_value")
    x = calc(x_elem.text)
    answer_elem = browser.find_element(By.CSS_SELECTOR, "#answer")
    answer_elem.send_keys(x)
    button2_elem = browser.find_element(By.CSS_SELECTOR, 'button[type="submit"]')
    button2_elem.click()

    time.sleep(10)

finally:
    time.sleep(1)
    browser.quit()
