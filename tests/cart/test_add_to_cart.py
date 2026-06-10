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
@allure.story("Real user click flow")
@allure.title("Pizza cart stable flow")
def test_cart_flow():

    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 25)
    actions = ActionChains(driver)

    try:

        driver.get(URL)

        wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))

        slider = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "section#product1"))
        )

        driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            slider
        )

        time.sleep(2)

        next_btn = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "a.slick-next"))
        )
        prev_btn = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "a.slick-prev"))
        )

        with allure.step("Проверили прокрутку слайдера вправо-влево"):

            with allure.step("Прокрутка вправо (NEXT)"):
                actions.move_to_element(next_btn).click().perform()
                time.sleep(2)

            with allure.step("Прокрутка влево (PREV)"):
                actions.move_to_element(prev_btn).click().perform()
                time.sleep(2)
        logger.info("Проверили прокрутку слайдера вправо-влево")

        def get_active(driver):
            slides = driver.find_elements(By.CSS_SELECTOR, "li.slick-active")
            return slides[0] if slides else False

        add_btn = wait.until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "li.slick-active a.add_to_cart_button")
            )
        )

        driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            add_btn
        )

        actions.move_to_element(add_btn).pause(0.3).click().perform()

        logger.info("Добавили в корзину")

        more_btn = wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "li.slick-active a.added_to_cart.wc-forward")
            )
        )

        assert more_btn.is_displayed()
        logger.info("Появилась кнопка Подробнее")

        img = wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, "li.slick-active img.wp-post-image")
            )
        )

        actions.move_to_element(img).click().perform()

        title = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "h1.product_title"))
        ).text

        assert "Пицца" in title
        logger.info(f"Открыта карточка: {title}")

    finally:
        driver.quit()
