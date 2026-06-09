import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.webdriver import WebDriver

service_ojb = Service("/Users/angel/Documents/chromeDriver/chromedriver")
driver:WebDriver = webdriver.Chrome(service=service_ojb)
driver.get("http://www.google.com")
driver.maximize_window()
print(driver.title)
print(driver.current_url)


time.sleep(3)
driver.close()