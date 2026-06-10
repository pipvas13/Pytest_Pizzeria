import allure
import logging

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


URL = "http://pizzeria.skillbox.cc/"

logger = logging.getLogger(__name__)


@allure.feature("Auth")
@allure.story("User login")
@allure.title("Login existing user")
def test_login_user():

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

        with allure.step("Открываем страницу входа"):
            logger.info("Переход в Мой аккаунт")

            account_link = wait.until(
                EC.element_to_be_clickable(
                    (By.CSS_SELECTOR, "a.account")
                )
            )

            actions.move_to_element(account_link).click().perform()

        with allure.step("Ввод логина"):

            username = wait.until(
                EC.presence_of_element_located((By.ID, "username"))
            )

            actions.move_to_element(username).click().perform()
            username.send_keys("Ivar")

            logger.info("Введён логин: Ivar")

        with allure.step("Ввод пароля"):

            password = wait.until(
                EC.presence_of_element_located((By.ID, "password"))
            )

            actions.move_to_element(password).click().perform()
            password.send_keys("12345")

            logger.info("Введён пароль")

        with allure.step("Показать пароль"):

            show_pass = wait.until(
                EC.element_to_be_clickable(
                    (By.CSS_SELECTOR, "span.show-password-input")
                )
            )

            actions.move_to_element(show_pass).click().perform()

            logger.info("Нажали показать пароль")

        with allure.step("Выполняем вход"):

            login_btn = wait.until(
                EC.element_to_be_clickable(
                    (By.CSS_SELECTOR, "button[name='login']")
                )
            )

            actions.move_to_element(login_btn).click().perform()

            logger.info("Нажата кнопка входа")

        with allure.step("Проверяем успешный вход"):

            my_account_page = wait.until(
                EC.presence_of_element_located(
                    (By.CSS_SELECTOR, "body.woocommerce-account")
                )
            )

            assert my_account_page is not None

            logger.info("Успешный вход в аккаунт")

    finally:
        driver.quit()
