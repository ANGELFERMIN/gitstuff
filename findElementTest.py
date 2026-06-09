import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By

service_ojb = Service("/Users/angel/Documents/chromeDriver/chromedriver")
driver : WebDriver= webdriver.Chrome(service=service_ojb)
driver.get("https://rahulshettyacademy.com/dropdownsPractise/#")
driver.find_element(By.ID, "autosuggest").send_keys("re")
time.sleep(2)
countries = driver.find_elements(By.CSS_SELECTOR, "li[class='ui-menu-item'] a")

for country in countries:
    if country.text== "Dominican Republic":
        country.click()
        break

assert driver.find_element(By.ID, "autosuggest").get_attribute("value") == "Dominican Republic"
time.sleep(5)