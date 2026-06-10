import time
import allure
import logging

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "http://pizzeria.skillbox.cc/"

logger = logging.getLogger(__name__)


@allure.feature("Cart")
@allure.story("Change quantity in cart")
@allure.title("Change pizza quantity via input field")
def test_change_amount():

    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 25)
    actions = ActionChains(driver)

    try:

        with allure.step("Открываем сайт"):
            logger.info("Открываем сайт")
            driver.get(URL)

        wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))

        with allure.step("Добавляем пиццу в корзину"):
            logger.info("Добавляем пиццу")

            pizza_card = wait.until(
                EC.presence_of_element_located(
                    (By.CSS_SELECTOR, "li.slick-active")
                )
            )

            actions.move_to_element(pizza_card).perform()
            time.sleep(1)

            add_btn = pizza_card.find_element(By.CSS_SELECTOR, "a.add_to_cart_button")
            actions.move_to_element(add_btn).click().perform()

        with allure.step("Переход в корзину"):
            cart_btn = wait.until(
                EC.element_to_be_clickable(
                    (By.CSS_SELECTOR, "a.cart-contents.wcmenucart-contents")
                )
            )

            actions.move_to_element(cart_btn).click().perform()

        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "body.woocommerce-cart")))

        with allure.step("Изменяем количество товара"):

            qty_input = wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "input.qty"))
            )

            actions.move_to_element(qty_input).click().perform()

            old_value = qty_input.get_attribute("value")
            logger.info(f"Старое количество: {old_value}")

            qty_input.clear()
            qty_input.send_keys("3")

        with allure.step("Обновляем корзину"):

            update_btn = wait.until(
                EC.element_to_be_clickable(
                    (By.CSS_SELECTOR, "button[name='update_cart']")
                )
            )

            actions.move_to_element(update_btn).click().perform()

        time.sleep(2)

        with allure.step("Проверяем новое количество"):

            qty_input_after = wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "input.qty"))
            )

            new_value = qty_input_after.get_attribute("value")

            logger.info(f"Новое количество: {new_value}")

            assert new_value == "3"

        with allure.step("Проверяем пересчет цены"):

            total_price = wait.until(
                EC.presence_of_element_located(
                    (By.CSS_SELECTOR, "tr.order-total .amount")
                )
            ).text

            logger.info(f"Итоговая сумма: {total_price}")

            assert "₽" in total_price

    finally:
        driver.quit()
