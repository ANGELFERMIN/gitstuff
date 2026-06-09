
from selenium.webdriver.common.by import By


def test_Sorting(brouserInstance):
    driver= brouserInstance
    driver.get("https://rahulshettyacademy.com/seleniumPractise/#/offers")
    driver.find_element(By.XPATH, "//span[text()='Veg/fruit name']").click()
    originalList = []
    lists = driver.find_elements(By.CSS_SELECTOR, "tr td:nth-child(1) ")
    new_list = []
    for list in lists:
        new_list.append(list.text)

    originalList = new_list.copy()

    new_list.sort()
    print(originalList)

    print(new_list)
    assert originalList == new_list