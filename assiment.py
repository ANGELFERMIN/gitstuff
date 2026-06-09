from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

service_ojb = Service("/Users/angel/Documents/chromeDriver/chromedriver")
driver : WebDriver= webdriver.Chrome(service=service_ojb)
driver.implicitly_wait(2)
driver.get("https://rahulshettyacademy.com/loginpagePractise/")
driver.find_element(By.PARTIAL_LINK_TEXT, "Free Access").click()
windowsOpened = driver.window_handles
driver.switch_to.window(windowsOpened[1])
extractEmail = driver.find_element(By.CSS_SELECTOR, "div p:nth-child(2)").text.split(" ")
email=""
for getEmail in extractEmail:
    if "@" in getEmail:
        email=getEmail
        break
driver.close()
driver.switch_to.window(windowsOpened[0])
driver.find_element(By.CSS_SELECTOR, "#username").send_keys(email)
driver.find_element(By.CSS_SELECTOR, "#password").send_keys("jnjubb")
driver.find_element(By.CSS_SELECTOR, "#terms").click()
driver.find_element(By.CSS_SELECTOR, "#signInBtn").click()
wait=WebDriverWait(driver,5)
wait.until(expected_conditions.visibility_of_element_located((By.CLASS_NAME, "alert-danger")))
print(driver.find_element(By.CLASS_NAME, "alert-danger").text)




