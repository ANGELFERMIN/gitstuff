
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC, expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

name="Angel"
expectedList=["Cucumber - 1 Kg", "Raspberry - 1/4 Kg", "Strawberry - 1/4 Kg"]
service_ojb = Service("/Users/angel/Documents/chromeDriver/chromedriver")
driver : WebDriver= webdriver.Chrome(service=service_ojb)
driver.implicitly_wait(2)
wait = WebDriverWait(driver, 10)
driver.get("https://rahulshettyacademy.com/seleniumPractise/")
driver.find_element(By.XPATH, "//input[@type='search']").send_keys("ber")
wait.until(
    lambda d: len(d.find_elements(By.XPATH, "//div[@class='products']/div")) < 10
)

results= driver.find_elements(By.XPATH, "//div[@class='products']/div")
actualList = []
count = len(results)
print(count)
assert count>0
for result in results:
    actualList.append( result.find_element(By.XPATH, "h4").text)
    result.find_element(By.XPATH, "div/button").click()
print(actualList)
assert expectedList == actualList
driver.find_element(By.XPATH, "//img[@alt='Cart']").click()
driver.find_element(By.XPATH, "//button[text()='PROCEED TO CHECKOUT']").click()

prices = driver.find_elements(By.CSS_SELECTOR,"tr td:last-child p")
sum=0
for price in prices:
    sum=sum+int(price.text)
print(sum)
totalAmount = int(driver.find_element(By.CSS_SELECTOR, ".totAmt").text)
assert sum == totalAmount


driver.find_element(By.CSS_SELECTOR, ".promoCode").send_keys("rahulshettyacademy")
driver.find_element(By.CSS_SELECTOR, ".promoBtn").click()
wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".promoInfo")))
print(driver.find_element(By.CSS_SELECTOR, ".promoInfo").text)
afterDiscount = driver.find_element(By.CSS_SELECTOR, ".discountAmt").text

assert totalAmount> float(afterDiscount)
