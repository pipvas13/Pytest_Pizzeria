from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


def add_product(driver, wait, actions):
    driver.get("http://pizzeria.skillbox.cc/")

    pizza = wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "li.slick-active"))
    )

    actions.move_to_element(pizza).perform()

    add_btn = pizza.find_element(By.CSS_SELECTOR, "a.add_to_cart_button")
    actions.move_to_element(add_btn).click().perform()

    wait.until(
        EC.presence_of_element_located(
            (By.CSS_SELECTOR, ".cart-contents, .wcmenucart-contents")
        )
    )


def go_to_checkout(driver, wait, actions):

    cart = wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "a.cart-contents, a.wcmenucart-contents")
        )
    )

    actions.move_to_element(cart).click().perform()

    wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "body.woocommerce-cart"))
    )

    checkout_btn = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "a.checkout-button"))
    )

    actions.move_to_element(checkout_btn).click().perform()


def apply_coupon(driver, wait, code):

    coupon_link = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "a.showcoupon"))
    )
    coupon_link.click()

    input_field = wait.until(
        EC.element_to_be_clickable((By.ID, "coupon_code"))
    )

    input_field.clear()
    input_field.send_keys(code)

    driver.find_element(By.NAME, "apply_coupon").click()


def get_error_text(driver):

    errors = driver.find_elements(
        By.CSS_SELECTOR,
        ".woocommerce-error, .woocommerce-message"
    )

    if not errors:
        return ""

    return errors[0].text
