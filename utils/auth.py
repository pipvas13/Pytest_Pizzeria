import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC

logger = logging.getLogger(__name__)


def login(driver, wait):
    logger.info("Открываем страницу авторизации")

    driver.get("http://pizzeria.skillbox.cc/my-account/")

    username = wait.until(
        EC.presence_of_element_located((By.ID, "username"))
    )
    username.clear()
    username.send_keys("Ivar")

    password = driver.find_element(By.ID, "password")
    password.clear()
    password.send_keys("12345")

    ActionChains(driver).move_to_element(
        driver.find_element(By.CSS_SELECTOR, "span.show-password-input")
    ).click().perform()

    driver.find_element(By.NAME, "login").click()

    wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "body.woocommerce-account"))
    )

    logger.info("Авторизация успешна")
