from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from utils.browserUtils import BrowserUtils


class Checkout_Confirmation(BrowserUtils):

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.checkout_button = (By.CSS_SELECTOR, ".btn-success")
        self.country_input = (By.ID, "country")
        self.country_option= (By.CSS_SELECTOR, ".suggestions ul")
        self.checkbox= (By.CSS_SELECTOR, "label[for='checkbox2']")
        self.submit_button = (By.CSS_SELECTOR, ".btn-success")
        self.success_message = (By.CLASS_NAME, "alert-success")
    def checkout(self):
        self.driver.find_element(*self.checkout_button).click()

    def enter_delivery_address(self, contry_name):
        self.driver.find_element(*self.country_input).send_keys(contry_name)

        WebDriverWait(self.driver, 20).until(
            expected_conditions.presence_of_element_located(self.country_option))
        list_contries = self.driver.find_elements(*self.country_option)

        for country in list_contries:
            if country.text.lower() == "india":
                country.click()
                break
        self.driver.find_element(*self.checkbox).click()
        self.driver.find_element(*self.submit_button).click()

    def validate_order(self):
        confirmation = self.driver.find_element(*self.success_message).text
        print(confirmation)
        assert "Success! Thank you!" in confirmation


