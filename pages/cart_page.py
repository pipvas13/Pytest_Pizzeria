from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


class CartPage:

    def __init__(self, driver, wait):
        self.driver = driver
        self.wait = wait

    def open(self):
        cart_btn = self.wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, "a.cart-contents.wcmenucart-contents")
            )
        )
        cart_btn.click()

    def go_to_checkout(self):
        checkout_btn = self.wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, "a.checkout-button")
            )
        )
        checkout_btn.click()
