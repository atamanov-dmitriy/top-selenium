from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import os

link = "http://suninjuly.github.io/file_input.html"
file_dir = os.path.abspath(os.path.dirname(__file__))
file_path = os.path.join(file_dir, 'requirements.txt')

try:
    browser = webdriver.Chrome()
    browser.get(link)

    input_name_elem = browser.find_element(By.CSS_SELECTOR, 'input[name="firstname"]')
    input_name_elem.send_keys("Ivan")
    input_lastname_elem = browser.find_element(By.CSS_SELECTOR, 'input[name="lastname"]')
    input_lastname_elem.send_keys("Ivanov")
    input_email_elem = browser.find_element(By.CSS_SELECTOR, 'input[name="email"]')
    input_email_elem.send_keys("ivanov@ya.ru")
    input_file_elem = browser.find_element(By.CSS_SELECTOR, 'input[name="file"]')
    input_file_elem.send_keys(file_path)

    button = browser.find_element(By.CSS_SELECTOR, 'button[type="submit"]')
    button.click()
    time.sleep(10)

finally:
    time.sleep(1)
    browser.quit()
