import time

import openpyxl
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

def update_excel_data(path_file, sesrchTern, colName, new_value):
    book = openpyxl.load_workbook(path_file)
    sheet = book.active
    Dict = {}

    for i in range(1, sheet.max_column + 1):
        if sheet.cell(row=1, column=i).value == colName:
            Dict["col"] = i
            break

    for i in range(1, sheet.max_row + 1):
        for j in range(1, sheet.max_column):
            if sheet.cell(row=i, column=j).value == sesrchTern:
                Dict["row"] = i
                break

    sheet.cell(row=int(Dict["row"]), column=int(Dict["col"])).value = new_value
    book.save(path_file)

path_file = "/Users/angel/Downloads/download.xlsx"

driver = webdriver.Chrome()
driver.implicitly_wait(5)
fruit_name= "Apple"
new_value=888
driver.get("http://rahulshettyacademy.com/upload-download-test/index.html")
driver.find_element(By.ID, "downloadButton").click()
time.sleep(1) 


update_excel_data(path_file,fruit_name,"price",new_value)
upload_file = driver.find_element(By.CSS_SELECTOR, "input[type='file']")
upload_file.send_keys(path_file)
wait = WebDriverWait(driver, 5)
toas_locate = (By.CSS_SELECTOR, ".Toastify__toast-body div:nth-child(2)")
wait.until(expected_conditions.visibility_of_element_located(toas_locate))
print(driver.find_element(*toas_locate).text)
colunn_price = driver.find_element(By.XPATH, "//div[text()='Price']").get_attribute("data-column-id")
price = int(driver.find_element(By.XPATH, "//div[text()='"+fruit_name+"']/parent::div/parent::div/div[@id='cell-"+colunn_price+"-undefined']").text)
print (price)
assert new_value == price
time.sleep(9 )
