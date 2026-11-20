import math
import os
import time

import pytest
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

stepik_login = os.environ["STEPIK_LOGIN"]
stepik_pasword = os.environ["STIPIK_PASSWORD"]

ids = [236895, 236896, 236897, 236898, 236899, 236903, 236904, 236905]


@pytest.mark.parametrize("id", ids)
def test_stepik_lessons(browser, id):
    link = f"https://stepik.org/lesson/{id}/step/1"
    browser.get(link)
    wait = WebDriverWait(browser, 5)

    link_element = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, 'a[href*= "auth=login"]'))
    )
    link_element.click()

    email_input_element = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, 'input[id="id_login_email"]'))
    )
    email_input_element.send_keys(stepik_login)

    login_input_element = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, 'input[id="id_login_password"]'))
    )
    login_input_element.send_keys(stepik_pasword)

    singin_button_element = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "button.sign-form__btn"))
    )
    singin_button_element.click()
    wait.until(EC.invisibility_of_element_located((By.CSS_SELECTOR, ".modal-dialog")))
    # Конец авторизации

    try:
        answer = math.log(int(time.time()))
        textarea_element = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "textarea.ember-text-area"))
        )
        textarea_element.send_keys(str(answer))
        answer_button = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[contains(normalize-space(), 'Отправить')]")
            )
        )
        answer_button.click()
    except TimeoutException:
        print(f"Урок {id}: уже пройден")

    correct_text_element = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, ".smart-hints__hint"))
    )

    assert correct_text_element.text == "Correct!"


# pytest -v --tb=line ./stepik/test_stepik.py
