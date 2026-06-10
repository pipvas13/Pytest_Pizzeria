import time
import allure
import logging
import re

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "http://pizzeria.skillbox.cc/"

logger = logging.getLogger(__name__)


@allure.feature("Catalog")
@allure.story("Filter desserts by price")
@allure.title("Filter desserts up to 140 rub")
def test_filter_desserts_by_price():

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

        with allure.step("Hover Меню"):
            logger.info("Наводим на меню")

            menu = wait.until(
                EC.presence_of_element_located(
                    (By.CSS_SELECTOR, "a[href*='product-category/menu']")
                )
            )

            actions.move_to_element(menu).perform()
            time.sleep(1)

        with allure.step("Открываем Десерты"):
            logger.info("Кликаем на Десерты")

            desserts = wait.until(
                EC.element_to_be_clickable(
                    (By.CSS_SELECTOR, "a[href*='/menu/deserts/']")
                )
            )

            actions.move_to_element(desserts).click().perform()

        wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))

        with allure.step("Устанавливаем цену до 140"):
            logger.info("Двигаем slider max влево")

            max_slider = wait.until(
                EC.presence_of_element_located(
                    (By.CSS_SELECTOR, ".ui-slider-handle:last-child")
                )
            )

            actions.move_to_element(max_slider).click().perform()
            time.sleep(1)

            actions.click_and_hold(max_slider).move_by_offset(-200, 0).release().perform()

        with allure.step("Применяем фильтр"):
            logger.info("Нажимаем кнопку Применить")

            apply_btn = wait.until(
                EC.element_to_be_clickable(
                    (By.CSS_SELECTOR, "button.button")
                )
            )

            actions.move_to_element(apply_btn).click().perform()

        time.sleep(2)

        with allure.step("Проверяем диапазон цен"):
            price_label = wait.until(
                EC.presence_of_element_located(
                    (By.CSS_SELECTOR, "div.price_label")
                )
            ).text

            logger.info(f"Цена после фильтра: {price_label}")

            nums = list(map(int, re.findall(r"\d+", price_label)))

            min_price = nums[0]
            max_price = nums[1]

            logger.info(f"MIN цена: {min_price}")
            logger.info(f"MAX цена: {max_price}")

            assert "Цена" in price_label
            assert max_price <= 140

            logger.info("Фильтр цены прошёл успешно")

    finally:
        driver.quit()
