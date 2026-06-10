import allure
import logging

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

logger = logging.getLogger(__name__)

URL = "http://pizzeria.skillbox.cc/"


def close_overlay(driver):
    try:
        driver.execute_script("""
            document.querySelectorAll('.blockUI, .blockOverlay')
                .forEach(el => el.remove());
        """)
    except Exception:
        pass


def fill_bonus_form(driver, name, phone):
    driver.find_element(By.ID, "bonus_username").clear()
    driver.find_element(By.ID, "bonus_username").send_keys(name)

    driver.find_element(By.ID, "bonus_phone").clear()
    driver.find_element(By.ID, "bonus_phone").send_keys(phone)


@allure.feature("Bonus program")
@allure.story("B001 activation")
def test_bonus_activation():

    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 25)

    try:
        driver.get(URL)
        driver.maximize_window()
        close_overlay(driver)

        bonus_link = wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, 'a[href="http://pizzeria.skillbox.cc/bonus/"]')
            )
        )
        bonus_link.click()

        wait.until(EC.presence_of_element_located((By.ID, "bonus_username")))

        fill_bonus_form(driver, "Иван", "+79852365656")

        driver.find_element(By.NAME, "bonus").click()

        alert = wait.until(EC.alert_is_present())
        logger.info(f"Alert text: {alert.text}")
        alert.accept()

        # 🔥 ВАЖНО: ждём текст, а не элемент
        wait.until(
            EC.text_to_be_present_in_element(
                (By.ID, "bonus_main"),
                "Ваша карта оформлена"
            )
        )

        result_text = driver.find_element(By.ID, "bonus_main").text

        logger.info(f"Result: {result_text}")

        assert "Ваша карта оформлена" in result_text

    finally:
        driver.quit()
