from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.webdriver import WebDriver

service_ojb = Service("/Users/angel/Documents/firefoxDriver/geckodriver")
driver : WebDriver= webdriver.Firefox(service=service_ojb)
driver.implicitly_wait(5)
driver.get("https://the-internet.herokuapp.com/iframe")
driver.switch_to.frame("mce_0_ifr")

driver.find_element(By.ID, "tinymce").clear()
driver.find_element(By.ID, "tinymce").send_keys("I am able to switc to a frame")
driver.switch_to.default_content()
print(driver.find_element(By.TAG_NAME, "h3").text)


