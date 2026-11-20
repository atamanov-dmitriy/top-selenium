from selenium import webdriver
from selenium.webdriver.common.by import By
import time

try: 
    browser = webdriver.Chrome()
    browser.get("https://SunInJuly.github.io/execute_script.html")

    button_element = browser.find_element(By.CSS_SELECTOR, "button")
    browser.execute_script("return arguments[0].scrollIntoView(true);", button_element)
    button_element.click()

    time.sleep(10)

finally:
    time.sleep(1)
    browser.quit()


