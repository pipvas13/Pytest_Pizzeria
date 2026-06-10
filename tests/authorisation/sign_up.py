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
@allure.story("User registration")
@allure.title("Register new user flow")
def test_register_user():

    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 25)
    actions = ActionChains(driver)

    try:

        with allure.step("Открываем главную страницу"):
            logger.info("Открываем сайт")
            driver.get(URL)

        wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))

        with allure.step("Открываем Мой аккаунт"):
            logger.info("Кликаем Мой аккаунт")

            my_account = wait.until(
                EC.element_to_be_clickable(
                    (By.CSS_SELECTOR, "a[href*='my-account']")
                )
            )

            actions.move_to_element(my_account).click().perform()

        with allure.step("Переход к регистрации"):
            logger.info("Открываем страницу регистрации")

            register_btn = wait.until(
                EC.element_to_be_clickable(
                    (By.CSS_SELECTOR, "button.custom-register-button")
                )
            )

            actions.move_to_element(register_btn).click().perform()

        with allure.step("Ввод username"):

            username = wait.until(
                EC.presence_of_element_located((By.ID, "reg_username"))
            )

            actions.move_to_element(username).click().perform()
            username.send_keys("Ivan")

            logger.info("Введён username: Ivan")

        with allure.step("Ввод email"):

            email = wait.until(
                EC.presence_of_element_located((By.ID, "reg_email"))
            )

            actions.move_to_element(email).click().perform()
            email.send_keys("petrova@test.ru")

            logger.info("Введён email: petrova@test.ru")

        with allure.step("Ввод пароля"):

            password = wait.until(
                EC.presence_of_element_located((By.ID, "reg_password"))
            )

            actions.move_to_element(password).click().perform()
            password.send_keys("12345")

            logger.info("Введён пароль")

        with allure.step("Отправка формы регистрации"):

            submit_btn = wait.until(
                EC.element_to_be_clickable(
                    (By.CSS_SELECTOR, "button[name='register']")
                )
            )

            actions.move_to_element(submit_btn).click().perform()

            logger.info("Форма отправлена")

        with allure.step("Проверяем успешную регистрацию"):

            success_block = wait.until(
                EC.presence_of_element_located(
                    (By.XPATH, "//*[contains(text(),'Регистрация завершена')]")
                )
            )

            text = success_block.text
            logger.info(f"Результат регистрации: {text}")

            assert "Регистрация завершена" in text

    finally:
        driver.quit()
