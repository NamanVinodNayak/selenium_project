import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://www.saucedemo.com/")
driver.implicitly_wait(2)

#Page Title
print(f"Page Title: {driver.title}")

#Login
driver.find_element(By.ID,"user-name").send_keys("standard_user")
driver.find_element(By.ID,"password").send_keys("secret_sauce")
driver.find_element(By.ID,"login-button").click()

WebDriverWait(driver,10).until(
    EC.url_contains("inventory")
)

assert "inventory" in driver.current_url
print("Login successful")

#Product
total_products = driver.find_elements(By.CSS_SELECTOR,".inventory_item")
print("-"*50)
product_count = len(total_products)
for product in total_products:
    print(product.text)
    print("-"*50)
    
assert product_count == 6, "Product count is not 6"


    
    
