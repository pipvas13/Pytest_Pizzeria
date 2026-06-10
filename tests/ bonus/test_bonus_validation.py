import allure
import logging
import pytest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

logger = logging.getLogger(__name__)

URL = "http://pizzeria.skillbox.cc/bonus/"


def fill_bonus_form(driver, name, phone):
    name_el = driver.find_element(By.ID, "bonus_username")
    phone_el = driver.find_element(By.ID, "bonus_phone")

    name_el.clear()
    name_el.send_keys(name)

    phone_el.clear()
    phone_el.send_keys(phone)


@pytest.mark.parametrize(
    "name, phone, expected_message",
    [
        ("", "+79852365656", "Имя"),
        ("Иван", "", "Телефон"),
        ("Иван", "abcde*#", "неверный формат"),
        ("Иван", "123", "неверный формат"),
    ]
)
@allure.feature("Bonus program")
@allure.story("B02-B05 validation")
def test_bonus_negative(name, phone, expected_message):

    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 20)

    try:
        # ================= FULLSCREEN =================
        driver.get(URL)
        driver.maximize_window()

        # ================= FORM =================
        fill_bonus_form(driver, name, phone)

        driver.find_element(By.NAME, "bonus").click()

        # ================= ERROR =================
        error_block = wait.until(
            EC.presence_of_element_located((By.ID, "bonus_content"))
        ).text

        logger.info(f"Error message: {error_block}")

        allure.attach(
            error_block,
            name="bonus_error",
            attachment_type=allure.attachment_type.TEXT
        )

        assert expected_message.lower() in error_block.lower()

    finally:
        driver.quit()
