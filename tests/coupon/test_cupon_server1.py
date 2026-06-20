import allure
import logging

from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from utils.auth import login
from utils.checkout_actions import add_product, go_to_checkout
from utils.driver import create_driver
from utils.urls import URL

logger = logging.getLogger(__name__)


# ================= BLOCK COUPON REQUEST =================
def block_coupon_request(driver):
    driver.execute_cdp_cmd("Network.enable", {})

    driver.execute_cdp_cmd(
        "Network.setBlockedURLs",
        {
            "urls": [
                "*coupon*",
                "*apply_coupon*",
                "*wc-ajax*coupon*",
                "*wc-ajax=apply_coupon*"
            ]
        }
    )


# ================= GET TOTAL =================
def get_total(driver):
    return driver.find_element(
        By.CSS_SELECTOR,
        "tr.order-total td .woocommerce-Price-amount"
    ).text


# ================= TEST =================
@allure.feature("Coupons Network")
@allure.story("Server failure handling")
@allure.title("Coupon API failure → should NOT apply discount")
def test_coupon_server_failure():

    driver = create_driver()
    wait = WebDriverWait(driver, 20)
    actions = ActionChains(driver)   # 🔥 ВАЖНО НЕ УБИРАТЬ

    try:
        # ================= LOGIN =================
        login(driver, wait)

        driver.get(URL)

        # ================= ADD PRODUCT =================
        add_product(driver, wait, actions)   # ✔ FIX

        # ================= CHECKOUT =================
        go_to_checkout(driver, wait, actions)

        wait.until(
            EC.presence_of_element_located((By.ID, "billing_first_name"))
        )

        # ================= BEFORE =================
        total_before = get_total(driver)
        logger.info(f"💰 ДО: {total_before}")

        # ================= BLOCK REQUEST =================
        block_coupon_request(driver)

        # ================= APPLY COUPON =================
        coupon_input = wait.until(
            EC.presence_of_element_located((By.ID, "coupon_code"))
        )

        # ⚠️ стабильный ввод без interactable проблем
        driver.execute_script(
            "arguments[0].value = arguments[1];",
            coupon_input,
            "GIVEMEHALYAVA"
        )

        # триггер через JS (без Selenium click)
        driver.execute_script("""
            const btn = document.querySelector('button[name="apply_coupon"]');
            if (btn) btn.click();
        """)

        # ================= RESULT =================
        driver.implicitly_wait(2)

        total_after = get_total(driver)

        discount_blocks = driver.find_elements(
            By.CSS_SELECTOR,
            "tr.cart-discount"
        )

        logger.info(f"💰 ПОСЛЕ: {total_after}")
        logger.info(f"DISCOUNT BLOCKS: {len(discount_blocks)}")

        # ================= ASSERT =================
        assert len(discount_blocks) == 0, "BUG: скидка применена при падении API"
        assert total_before == total_after, "BUG: сумма изменилась"

    finally:
        driver.quit()