import allure
import logging
from datetime import datetime, timedelta
from utils.auth import login

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


URL = "http://pizzeria.skillbox.cc/"

logger = logging.getLogger(__name__)


@allure.feature("Checkout")
@allure.story("Checkout via cart flow")
@allure.title("Order from cart to checkout")
def test_checkout_flow():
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
            logger.info("Начинаем авторизацию")

            login(driver, wait)

            logger.info("Пользователь авторизован")

        with allure.step("Открываем сайт"):
            logger.info("Открываем сайт")
            driver.get(URL)

        wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))

        with allure.step("Добавляем товар"):

            pizza = wait.until(
                EC.presence_of_element_located(
                    (By.CSS_SELECTOR, "li.slick-active")
                )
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

        wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "body.woocommerce-cart"))
        )

        logger.info("Корзина открыта")

        with allure.step("Переходим к оформлению заказа"):

            checkout_btn = wait.until(
                EC.element_to_be_clickable(
                    (By.CSS_SELECTOR, "a.checkout-button")
                )
            )

            actions.move_to_element(checkout_btn).click().perform()

            logger.info("Перешли на checkout")

        with allure.step("Проверка страницы checkout"):

            wait.until(
                EC.presence_of_element_located((By.ID, "billing_first_name"))
            )

        with allure.step("Заполняем имя"):
            first_name = driver.find_element(By.ID, "billing_first_name")
            first_name.click()
            first_name.clear()
            first_name.send_keys("Иван")

        with allure.step("Заполняем фамилию"):
            last_name = driver.find_element(By.ID, "billing_last_name")
            last_name.click()
            last_name.clear()
            last_name.send_keys("Иванов")

        with allure.step("Дата заказа"):

            date_input = driver.find_element(By.ID, "order_date")

            tomorrow = (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")

            driver.execute_script(
                "arguments[0].value = arguments[1]",
                date_input,
                tomorrow
            )

            logger.info(f"Дата: {tomorrow}")

        with allure.step("Выбор страны Belarus"):
            country = wait.until(
                EC.element_to_be_clickable(
                    (By.ID, "select2-billing_country-container")
                )
            )
            actions.move_to_element(country).click().perform()

            belarus = wait.until(
                EC.element_to_be_clickable(
                    (By.XPATH, "//li[contains(text(),'Belarus')]")
                )
            )
            actions.move_to_element(belarus).click().perform()

            logger.info("Страна выбрана: Belarus")

        with allure.step("Ввод адреса"):
            address = wait.until(
                EC.presence_of_element_located((By.ID, "billing_address_1"))
            )
            address.clear()
            address.send_keys("Орлова 19")

            logger.info("Адрес введён")

        with allure.step("Ввод города"):
            city = wait.until(
                EC.presence_of_element_located((By.ID, "billing_city"))
            )
            city.clear()
            city.send_keys("Иваново")

            logger.info("Город введён")

        with allure.step("Ввод области"):
            state = wait.until(
                EC.presence_of_element_located((By.ID, "billing_state"))
            )
            state.clear()
            state.send_keys("Ивановская")

            logger.info("Область введена")

        with allure.step("Ввод индекса"):
            postcode = wait.until(
                EC.presence_of_element_located((By.ID, "billing_postcode"))
            )
            postcode.clear()
            postcode.send_keys("123456")

            logger.info("Индекс введён")

        with allure.step("Ввод телефона"):
            phone = wait.until(
                EC.presence_of_element_located((By.ID, "billing_phone"))
            )
            phone.clear()
            phone.send_keys("79852365656")

            logger.info("Телефон введён")
        with allure.step("Выбор оплаты"):

            cod = driver.find_element(By.ID, "payment_method_cod")
            actions.move_to_element(cod).click().perform()

        with allure.step("Согласие"):

            terms = driver.find_element(By.ID, "terms")
            actions.move_to_element(terms).click().perform()

        with allure.step("Оформление заказа"):

            place_order = wait.until(
                EC.element_to_be_clickable((By.ID, "place_order"))
            )

            actions.move_to_element(place_order).click().perform()

            logger.info("Заказ оформлен")

    finally:
        driver.quit()
