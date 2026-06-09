import json
import os
import sys

import pytest
sys.path.append( os.path.dirname( os.path.dirname( os.path.abspath( __file__ ) ) ) )

from pageObjects.login import LoginPage
#pytest -n 2 -m smoke --browser_name firefox --html reports/report.html

test_data_path = "../data/test_e2eTestFramework.json"
with open(test_data_path) as f:
    test_data = json.load(f)
    test_list= test_data["data"]
@pytest.mark.smoke
@pytest.mark.parametrize("test_list_item",test_list)
def test_e2e(brouserInstance,test_list_item):
    driver =brouserInstance
    loginPage= LoginPage(driver)
    print(str(loginPage.getTitle()))
    shop_page = loginPage.login(test_list_item["useEmail"],test_list_item["userPassword"])
    shop_page.add_product_to_cart(test_list_item["productName"])
    print(str(shop_page.getTitle()))
    checkout_confirmation=shop_page.goToCart()
    print(str(checkout_confirmation.getTitle()))
    checkout_confirmation.checkout()
    checkout_confirmation.enter_delivery_address(test_list_item["country"])
    checkout_confirmation.validate_order()



