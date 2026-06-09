import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait

service_ojb = Service("/Users/angel/Documents/chromeDriver/chromedriver")
driver:WebDriver = webdriver.Chrome(service=service_ojb)

driver.get("http://rahulshettyacademy.com/angularpractice")
driver.implicitly_wait(5)
#//a[contains(@href, 'shop')]
# a[href*='shop']
driver.find_element(By.CSS_SELECTOR, "a[href*='shop']").click()
product_list =  driver.find_elements(By.XPATH, "//div[@class = 'card h-100']")

for product in product_list:
    if product.find_element(By.XPATH, "div/h4").text=="Nokia Edge":

        product.find_element(By.XPATH, "div/button").click()

driver.find_element(By.XPATH, "//a[contains(text(),' Checkout')]").click()
driver.find_element(By.CSS_SELECTOR, ".btn-success").click()
driver.find_element(By.ID, "country").send_keys("in")

WebDriverWait(driver, 20).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, ".suggestions ul")))
list_contries  = driver.find_elements(By.CSS_SELECTOR, ".suggestions ul")

for country in list_contries:
    if country.text.lower()=="india":
        country.click()
        break
driver.find_element(By.CSS_SELECTOR, "label[for='checkbox2']").click()
driver.find_element(By.CSS_SELECTOR, ".btn-success").click()

confirmation  = driver.find_element(By.CLASS_NAME, "alert-success").text
print(confirmation)
assert confirmation in "Success!"

time.sleep(5)