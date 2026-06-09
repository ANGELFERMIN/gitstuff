import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.select import Select

service_ojb = Service("/Users/angel/Documents/chromeDriver/chromedriver")
driver:WebDriver = webdriver.Chrome(service=service_ojb)
driver.get("http://rahulshettyacademy.com/angularpractice")
driver.find_element(By.CSS_SELECTOR, "input[name='name']").send_keys("Angel")
driver.find_element(By.NAME, "email").send_keys("angelfermin@gmail.com")
driver.find_element(By.ID, "exampleInputPassword1").send_keys("1111111111")
driver.find_element(By.ID, "exampleCheck1").click()
driver.find_element(By.CSS_SELECTOR,"#inlineRadio1").click()
dropdown = Select(driver.find_element(By.ID, "exampleFormControlSelect1"))
dropdown.select_by_visible_text("Female")
dropdown.select_by_index(0)
driver.find_element(By.XPATH, "//input[@type='submit']").click()

message = driver.find_element(By.CLASS_NAME, "alert-success").text
print(message)
tres:WebElement = driver.find_element(By.XPATH,"(//input[@type='text'])[3]")
tres.send_keys("Hello again")
tres.clear()
assert "Success" in message

time.sleep(5)