import time

from charset_normalizer import detect
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
name="Angel"
service_ojb = Service("/Users/angel/Documents/chromeDriver/chromedriver")
driver : WebDriver= webdriver.Chrome(service=service_ojb)
driver.implicitly_wait(10)
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
action = ActionChains(driver)
action.move_to_element(driver.find_element(By.CSS_SELECTOR,"#mousehover")).perform()
#action.context_click() clic derecho
#action.drag_and_drop()
time.sleep(5)
action.move_to_element(driver.find_element(By.LINK_TEXT, "Reload")).click().perform()
time.sleep(5)
