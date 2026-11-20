import time
import unittest

from selenium import webdriver
from selenium.webdriver.common.by import By


class TestAbs(unittest.TestCase):
    def test_web_page(self):
        try:
            browser = webdriver.Chrome()
            browser.get("http://suninjuly.github.io/registration1.html")

            input_first_element = browser.find_element(
                By.CSS_SELECTOR, ".first[required]"
            )
            input_first_element.send_keys("Конст")
            input_last_element = browser.find_element(
                By.CSS_SELECTOR, ".second[required]"
            )
            input_last_element.send_keys("Конст")
            input_email_element = browser.find_element(
                By.CSS_SELECTOR, ".third[required]"
            )
            input_email_element.send_keys("k_konstantinopolskiy@mail.ru")

            button_element = browser.find_element(By.CSS_SELECTOR, "button.btn")
            button_element.click()

            time.sleep(2)

            welcome_text_elt = browser.find_element(By.CSS_SELECTOR, "h1")
            welcome_text = welcome_text_elt.text

            self.assertEqual(
                welcome_text,
                "Congratulations! You have successfully registered!",
                "Should be absolute value of a number",
            )

        finally:
            # ожидание чтобы визуально оценить результаты прохождения скрипта
            time.sleep(2)
            # закрываем браузер после всех манипуляций
            browser.quit()

    def test_web_page_2(self):
        try:
            browser = webdriver.Chrome()
            browser.get("http://suninjuly.github.io/registration2.html")

            input_first_element = browser.find_element(
                By.CSS_SELECTOR, ".first[required]"
            )
            input_first_element.send_keys("Конст")
            input_last_element = browser.find_element(
                By.CSS_SELECTOR, ".second[required]"
            )
            input_last_element.send_keys("Конст")

            button_element = browser.find_element(By.CSS_SELECTOR, "button.btn")
            button_element.click()

            time.sleep(2)

            welcome_text_elt = browser.find_element(By.CSS_SELECTOR, "h1")
            welcome_text = welcome_text_elt.text

            self.assertEqual(
                welcome_text,
                "Congratulations! You have successfully registered!",
                "Should be absolute value of a number",
            )

        finally:
            # ожидание чтобы визуально оценить результаты прохождения скрипта
            time.sleep(2)
            # закрываем браузер после всех манипуляций
            browser.quit()


if __name__ == "__main__":
    unittest.main()
