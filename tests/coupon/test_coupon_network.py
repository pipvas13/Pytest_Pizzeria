import allure
import logging
import time

from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from utils.auth import login
from utils.checkout_actions import (
    add_product,
    go_to_checkout,
    apply_coupon
)
from utils.checkout_form import fill_checkout_form, accept_terms
from utils.driver import create_driver

logger = logging.getLogger(__name__)

URL = "http://pizzeria.skillbox.cc/"


def close_overlay(driver):
    """убираем блокирующий overlay WooCommerce"""
    try:
        driver.execute_script("""
            document.querySelectorAll('.blockUI, .blockOverlay')
                .forEach(el => el.remove());
        """)
    except Exception:
        pass


@allure.feature("Coupons Network")
@allure.story("Coupon reuse validation")
@allure.title("Coupon reuse + full checkout flow")
def test_coupon_network():

    driver = create_driver()
    wait = WebDriverWait(driver, 25)
    actions = ActionChains(driver)

    coupon = "GIVEMEHALYAVA"

    try:

        with allure.step("Авторизация"):
            login(driver, wait)
            logger.info("Авторизация успешна")

            time.sleep(1)
            close_overlay(driver)

        driver.get(URL)

        with allure.step("Первый заказ"):

            add_product(driver, wait, actions)
            go_to_checkout(driver, wait, actions)

            wait.until(EC.presence_of_element_located((By.ID, "billing_first_name")))

            apply_coupon(driver, wait, coupon)

            discount_text = wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "tr.cart-discount"))
            ).text.lower()

            assert coupon.lower() in discount_text

            fill_checkout_form(driver, wait, actions)
            accept_terms(driver, wait)

            driver.find_element(By.ID, "place_order").click()

            logger.info("Первый заказ оформлен")

        with allure.step("Повторное использование купона"):

            driver.get(URL)
            close_overlay(driver)

            add_product(driver, wait, actions)
            go_to_checkout(driver, wait, actions)

            wait.until(EC.presence_of_element_located((By.ID, "billing_first_name")))

            apply_coupon(driver, wait, coupon)

            time.sleep(2)

            page_text = driver.find_element(By.TAG_NAME, "body").text.lower()

            logger.info(f"DOM после повторного купона: {page_text[:300]}")

            assert "coupon code applied successfully" in page_text or "скид" in page_text

            logger.info("Купон применился повторно (зафиксирован баг)")

    finally:
        driver.quit()
