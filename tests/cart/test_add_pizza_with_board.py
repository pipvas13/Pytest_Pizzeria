import allure
import logging

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC

URL = "http://pizzeria.skillbox.cc/"

logger = logging.getLogger(__name__)

@allure.feature("Cart")
@allure.story("Add pizza with board pack")
@allure.title("Add pizza with extra board and go to cart")
def test_add_pizza_with_board():

    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 25)
    actions = ActionChains(driver)

    try:

        with allure.step("Открываем сайт"):
            driver.get(URL)
            logger.info("Открыли сайт")
        wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))

        with allure.step("Открываем карточку товара"):

            product_card = wait.until(
                EC.presence_of_element_located(
                    (By.CSS_SELECTOR, "li.slick-active img.wp-post-image")
                )
            )

            actions.move_to_element(product_card).click().perform()
            logger.info("Перешли в карточку товара")

        with allure.step("Проверяем загрузку карточки"):

            wait.until(
                EC.presence_of_element_located(
                    (By.CSS_SELECTOR, "h1.product_title")
                )
            )

        with allure.step("Выбираем сырный бортик"):

            select_element = wait.until(
                EC.presence_of_element_located((By.ID, "board_pack"))
            )

            select = Select(select_element)
            select.select_by_value("55.00")
            logger.info("Выбрали сырный бортик")

        with allure.step("Добавляем пиццу в корзину"):

            add_btn = wait.until(
                EC.element_to_be_clickable(
                    (By.CSS_SELECTOR, "button.single_add_to_cart_button")
                )
            )

            actions.move_to_element(add_btn).click().perform()

        with allure.step("Переходим в корзину"):

            cart_btn = wait.until(
                EC.element_to_be_clickable(
                    (By.CSS_SELECTOR, "a.cart-contents.wcmenucart-contents")
                )
            )

            driver.execute_script(
                "arguments[0].scrollIntoView({block:'center'});",
                cart_btn
            )

            actions.move_to_element(cart_btn).click().perform()
            logger.info("Перешли в корзину")
      
        with allure.step("Проверяем загрузку корзины"):

            wait.until(
                EC.presence_of_element_located(
                    (By.CSS_SELECTOR, "body.woocommerce-cart")
                )
            )

            logger.info("Корзина открыта успешно")

    finally:
        driver.quit()
