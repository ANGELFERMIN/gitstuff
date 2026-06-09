import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
name="Angel"
service_ojb = Service("/Users/angel/Documents/chromeDriver/chromedriver")
driver : WebDriver= webdriver.Chrome(service=service_ojb)
driver.implicitly_wait(10)
driver.get("https://rahulshettyacademy.com/seleniumPractise/")
driver.find_element(By.XPATH, "//input[@type='search']").send_keys("ber")
time.sleep(2)

results= driver.find_elements(By.XPATH, "//div[@class='products']/div")

count = len(results)
print(count)
assert count>0
for result in results:

    result.find_element(By.XPATH, "div/button").click()

driver.find_element(By.XPATH, "//img[@alt='Cart']").click()
driver.find_element(By.XPATH, "//button[text()='PROCEED TO CHECKOUT']").click()

driver.find_element(By.CSS_SELECTOR, ".promoCode").send_keys("rahulshettyacademy")
driver.find_element(By.CSS_SELECTOR, ".promoBtn").click()

print(driver.find_element(By.CSS_SELECTOR, ".promoInfo").text)


time.sleep(2)
