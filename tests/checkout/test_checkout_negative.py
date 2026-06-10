import allure
import logging

from datetime import datetime, timedelta

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from utils.auth import login   # 👈 ВОТ ЭТО ГЛАВНОЕ

URL = "http://pizzeria.skillbox.cc/"

logger = logging.getLogger(__name__)


@allure.feature("Checkout")
@allure.story("Negative checkout flow")
@allure.title("Checkout negative test with auth")
def test_negative_checkout_flow():

    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False
        }
    )

    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 25)
    actions = ActionChains(driver)

    try:
        with allure.step("Авторизация пользователя"):
            login(driver, wait)
            logger.info("Пользователь авторизован")

        with allure.step("Добавляем товар"):

            driver.get(URL)

            pizza = wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "li.slick-active"))
            )

            actions.move_to_element(pizza).perform()

            add_btn = pizza.find_element(By.CSS_SELECTOR, "a.add_to_cart_button")
            actions.move_to_element(add_btn).click().perform()

            logger.info("Товар добавлен")

        with allure.step("Переход в корзину"):

            cart_btn = wait.until(
                EC.element_to_be_clickable(
                    (By.CSS_SELECTOR, "a.cart-contents.wcmenucart-contents")
                )
            )

            actions.move_to_element(cart_btn).click().perform()

        with allure.step("Переход в checkout"):

            checkout_btn = wait.until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, "a.checkout-button"))
            )

            checkout_btn.click()

            logger.info("Перешли в checkout")

        wait.until(
            EC.presence_of_element_located((By.ID, "billing_first_name"))
        )

        with allure.step("Негативные данные"):

            fields = [
                ("billing_first_name", "123"),
                ("billing_last_name", "999"),
                ("billing_city", "456"),
                ("billing_state", "777"),
                ("billing_postcode", "12"),
            ]

            for field_id, value in fields:
                field = driver.find_element(By.ID, field_id)

                field.click()
                field.clear()
                field.send_keys(value)

                logger.info(f"{field_id}: {value}")

        # =========================
        # 6. Вчерашняя дата
        # =========================
        with allure.step("Негативная дата"):

            date_field = driver.find_element(By.ID, "order_date")

            yesterday = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")

            driver.execute_script(
                "arguments[0].value = arguments[1]",
                date_field,
                yesterday
            )

            logger.info(f"Дата: {yesterday}")

        # =========================
        # 7. Проверка ошибок
        # =========================
        with allure.step("Проверка ошибок"):

            errors = driver.find_elements(By.CLASS_NAME, "woocommerce-invalid")

            logger.info(f"Ошибок найдено: {len(errors)}")

            assert len(errors) > 0

        with allure.step("Пробуем оформить заказ"):

            place_order = wait.until(
                EC.element_to_be_clickable((By.ID, "place_order"))
            )

            actions.move_to_element(place_order).click().perform()

            logger.info("Попытка оформления заказа выполнена")

        with allure.step("Проверяем ошибки валидации"):

            errors = wait.until(
                lambda d: d.find_elements(By.CSS_SELECTOR, ".woocommerce-invalid, .woocommerce-error, .field-error")
            )

            logger.info(f"Ошибок найдено: {len(errors)}")

            assert len(errors) > 0

        with allure.step("Сохраняем URL страницы"):
            allure.attach(
                driver.page_source,
                name="page_source",
                attachment_type=allure.attachment_type.HTML
            )

    finally:
        driver.quit()
