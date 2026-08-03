from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
# driver.get("https://the-internet.herokuapp.com/login")
# time.sleep(2)


driver.find_element(By.XPATH, "//input[@id='username']").send_keys("tomsmith")
time.sleep(1)
driver.find_element(By.XPATH, "//input[@id='password']").send_keys("SuperSecretPassword!")
time.sleep(1)
driver.find_element(By.XPATH, "//button[@type='submit']").click()
time.sleep(3)
message = driver.find_element(By.XPATH, "//div[@id='flash']").text
assert "You logged into a secure area!" in message, "Login failed"
print("Login successful")

#checkboxes
driver.get("https://the-internet.herokuapp.com/checkboxes")
time.sleep(2)
driver.find_element(By.XPATH,"/html/body/div[2]/div/div/form/input").click()
time.sleep(2)
selected1 = driver.find_element(By.XPATH,"(//input[@type='checkbox'])[1]").is_selected()
print(selected1)
assert selected1 == True, "Checkbox 1 is not selected"

driver.find_element(By.XPATH,"(//input[@type='checkbox'])[1]").click()
selected2 = driver.find_element(By.XPATH,"/html/body/div[2]/div/div/form/input").is_selected()
print(selected2)
time.sleep(2)
assert selected2 == False, "Checkbox 1 is still selected"


driver.close()
