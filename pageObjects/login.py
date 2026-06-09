from selenium.webdriver.common.by import By

from pageObjects.ShopPage import ShopPage
from utils.browserUtils import BrowserUtils


class LoginPage(BrowserUtils):

    def __init__(self, driver):
        super().__init__(driver)
        self.driver= driver
        self.user_input=(By.ID, "username")
        self.pass_input=(By.ID, "password")
        self.submit_BT= (By.ID, "signInBtn")

    def login(self,user_name, password):
        self.driver.find_element( *self.user_input).send_keys(user_name)
        self.driver.find_element( *self.pass_input).send_keys(password)  # Learning@830$3mK2
        self.driver.find_element(*self.submit_BT).click()
        shop_page = ShopPage(self.driver)
        return shop_page

