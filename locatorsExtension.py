import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement

service_ojb = Service("/Users/angel/Documents/chromeDriver/chromedriver")
driver:WebDriver = webdriver.Chrome(service=service_ojb)
driver.get("https://rahulshettyacademy.com/client/")
driver.find_element(By.LINK_TEXT, "Forgot password?").click()
driver.find_element(By.XPATH, "//form/div[1]/input").send_keys("demo@gmail.com")
driver.find_element(By.CSS_SELECTOR, "form div:nth-child(2) input").send_keys("12345678")
driver.find_element(By.CSS_SELECTOR, "#confirmPassword").send_keys("12345678")
driver.find_element(By.XPATH, "//button[text()='Save New Password']").click()


time.sleep(5)