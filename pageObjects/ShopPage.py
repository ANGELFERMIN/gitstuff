from selenium.webdriver.common.by import By

from pageObjects.checkout_confirmation import Checkout_Confirmation
from utils.browserUtils import BrowserUtils

class ShopPage(BrowserUtils):

    def __init__(self, driver):
        super().__init__(driver)
        self.driver= driver
        self.product_carts= (By.XPATH, "//div[@class = 'card h-100']")
        self.checkout_button = (By.XPATH, "//a[contains(text(),' Checkout')]")

    def add_product_to_cart(self,product_name):
        product_list = self.driver.find_elements(*self.product_carts)

        for product in product_list:
            if product.find_element(By.XPATH, "div/h4").text == product_name:
                product.find_element(By.XPATH, "div/button").click()
                break
    def goToCart(self):
        self.driver.find_element( *self.checkout_button).click()
        checkout_confirmation= Checkout_Confirmation(self.driver)
        return checkout_confirmation