from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


def fill_checkout_form(driver, wait, actions):
    wait.until(EC.presence_of_element_located((By.ID, "billing_first_name")))

    first_name = driver.find_element(By.ID, "billing_first_name")
    first_name.clear()
    first_name.send_keys("Иван")

    last_name = driver.find_element(By.ID, "billing_last_name")
    last_name.clear()
    last_name.send_keys("Иванов")

    address = driver.find_element(By.ID, "billing_address_1")
    address.clear()
    address.send_keys("Орлова 19")

    city = driver.find_element(By.ID, "billing_city")
    city.clear()
    city.send_keys("Иваново")

    state = driver.find_element(By.ID, "billing_state")
    state.clear()
    state.send_keys("Ивановская")

    postcode = driver.find_element(By.ID, "billing_postcode")
    postcode.clear()
    postcode.send_keys("123456")

    phone = driver.find_element(By.ID, "billing_phone")
    phone.clear()
    phone.send_keys("79852365656")


def accept_terms(driver, wait):
    terms = wait.until(
        EC.element_to_be_clickable((By.ID, "terms"))
    )

    if not terms.is_selected():
        terms.click()
