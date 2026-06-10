import allure
import logging
import time

from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from utils.auth import login
from utils.checkout_actions import add_product, go_to_checkout, apply_coupon
from utils.driver import create_driver
from utils.urls import URL

logger = logging.getLogger(__name__)


def block_coupon_request(driver):
    driver.execute_cdp_cmd("Network.enable", {})
    driver.execute_cdp_cmd(
        "Network.setBlockedURLs",
        {"urls": ["*coupon*", "*apply_coupon*"]}
    )

@allure.feature("Coupons Network")
@allure.story("Server failure handling")
@allure.title("Coupon API failure → should NOT apply discount")
def test_coupon_server_failure():

    driver = create_driver()
    wait = WebDriverWait(driver, 25)
    actions = ActionChains(driver)

    coupon = "GIVEMEHALYAVA"

    try:

        with allure.step("Авторизация"):
            login(driver, wait)

        driver.get(URL)

        with allure.step("Добавляем товар"):
            add_product(driver, wait, actions)

        with allure.step("Переход в checkout"):
            go_to_checkout(driver, wait, actions)

        wait.until(EC.presence_of_element_located((By.ID, "billing_first_name")))

        total_before = driver.find_element(By.CSS_SELECTOR, "tr.order-total").text

        with allure.step("Блокируем сервер купонов"):
            block_coupon_request(driver)

        with allure.step("Применяем купон при падении сервера"):
            apply_coupon(driver, wait, coupon)
            time.sleep(2)

        total_after = driver.find_element(By.CSS_SELECTOR, "tr.order-total").text

        discount_blocks = driver.find_elements(By.CSS_SELECTOR, "tr.cart-discount")

        logger.info(f"До: {total_before}")
        logger.info(f"После: {total_after}")
        logger.info(f"Discount blocks: {len(discount_blocks)}")

        with allure.step("Фиксируем баг поведения купона"):

            if len(discount_blocks) > 0:
                allure.attach(
                    driver.get_screenshot_as_png(),
                    name="coupon_bug",
                    attachment_type=allure.attachment_type.PNG
                )

                assert False, (
                    "BUG: скидка применена даже при падении сервера купонов"
                )

            assert total_before == total_after, (
                "BUG: сумма изменилась при недоступном сервере купонов"
            )

    finally:
        driver.quit()
