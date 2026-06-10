from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from datetime import datetime, timedelta


class CheckoutPage:

    def __init__(self, driver, wait):
        self.driver = driver
        self.wait = wait

    def wait_loaded(self):
        self.wait.until(
            EC.visibility_of_element_located((By.ID, "billing_first_name"))
        )

    def fill_form(self):

        first_name = self.driver.find_element(By.ID, "billing_first_name")
        first_name.clear()
        first_name.send_keys("Иван")

        last_name = self.driver.find_element(By.ID, "billing_last_name")
        last_name.clear()
        last_name.send_keys("Иванов")

        date_input = self.driver.find_element(By.ID, "order_date")
        tomorrow = (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")

        self.driver.execute_script(
            "arguments[0].value = arguments[1]",
            date_input,
            tomorrow
        )

        country = self.wait.until(
            EC.element_to_be_clickable((By.ID, "select2-billing_country-container"))
        )
        country.click()

        self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//li[contains(text(),'Belarus')]"))
        ).click()

        self.driver.find_element(By.ID, "billing_address_1").send_keys("Орлова 19")
        self.driver.find_element(By.ID, "billing_city").send_keys("Иваново")
        self.driver.find_element(By.ID, "billing_state").send_keys("Ивановская")
        self.driver.find_element(By.ID, "billing_postcode").send_keys("123456")
        self.driver.find_element(By.ID, "billing_phone").send_keys("79852365656")

        self.driver.find_element(By.ID, "payment_method_cod").click()
        self.driver.find_element(By.ID, "terms").click()

    def place_order(self):
        btn = self.wait.until(
            EC.element_to_be_clickable((By.ID, "place_order"))
        )
        btn.click()
