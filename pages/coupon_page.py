from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


class CouponPage:

    def __init__(self, driver, wait):
        self.driver = driver
        self.wait = wait

    def apply_coupon(self, code):

        coupon_link = self.wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "a.showcoupon"))
        )
        coupon_link.click()

        input_field = self.wait.until(
            EC.visibility_of_element_located((By.ID, "coupon_code"))
        )

        input_field.clear()
        input_field.send_keys(code)

        apply_btn = self.wait.until(
            EC.element_to_be_clickable((By.NAME, "apply_coupon"))
        )
        apply_btn.click()
