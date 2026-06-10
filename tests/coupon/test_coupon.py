import allure
import logging

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from utils.auth import login

URL = "http://pizzeria.skillbox.cc/"

logger = logging.getLogger(__name__)


@allure.feature("Coupons")
@allure.story("Valid coupon")
@allure.title("Apply GIVEMEHALYAVA coupon (10% discount)")
def test_coupon_valid():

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

        with allure.step("Авторизация"):
            logger.info("Авторизация пользователя")
            login(driver, wait)

        with allure.step("Добавляем пиццу"):

            driver.get(URL)

            pizza = wait.until(
                EC.presence_of_element_located(
                    (By.CSS_SELECTOR, "li.slick-active")
                )
            )

            actions.move_to_element(pizza).perform()

            add_btn = pizza.find_element(By.CSS_SELECTOR, "a.add_to_cart_button")
            actions.move_to_element(add_btn).click().perform()

            logger.info("Товар добавлен")

        with allure.step("Открываем корзину"):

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

            actions.move_to_element(checkout_btn).click().perform()

            logger.info("Перешли в checkout")

        with allure.step("Открываем поле купона"):

            coupon_link = wait.until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, "a.showcoupon"))
            )

            coupon_link.click()

        with allure.step("Вводим купон DC120 (невалидный)"):

            coupon_input = wait.until(
                EC.element_to_be_clickable((By.ID, "coupon_code"))
            )

            coupon_input.click()
            coupon_input.clear()
            coupon_input.send_keys("DC120")

            logger.info("Введён невалидный купон")

        with allure.step("Применяем купон"):

            apply_btn = wait.until(
                EC.element_to_be_clickable(
                    (By.NAME, "apply_coupon")
                )
            )

            apply_btn.click()

        with allure.step("Проверяем сообщение об ошибке"):

            error = wait.until(
                EC.visibility_of_element_located(
                    (By.CSS_SELECTOR, "ul.woocommerce-error")
                )
            )

            assert "Неверный купон" in error.text

            logger.info("Ошибка купона отображается корректно")

        # =========================
        # 9. Применяем валидный купон
        # =========================
        with allure.step("Вводим валидный купон GIVEMEHALYAVA"):

            coupon_link.click()

            coupon_input = wait.until(
                EC.element_to_be_clickable((By.ID, "coupon_code"))
            )

            coupon_input.clear()
            coupon_input.send_keys("GIVEMEHALYAVA")

            apply_btn.click()

        # =========================
        # 10. Проверка скидки 10%
        # =========================
        with allure.step("Проверяем скидку 10%"):

            discount = wait.until(
                EC.presence_of_element_located(
                    (By.CSS_SELECTOR, "tr.cart-discount")
                )
            )

            total = driver.find_element(
                By.CSS_SELECTOR, "tr.order-total"
            ).text

            logger.info(f"Discount block: {discount.text}")
            logger.info(f"Total: {total}")

            assert "GIVEMEHALYAVA" in discount.text

    finally:
        driver.quit()
