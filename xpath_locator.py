from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/login")
time.sleep(2)


driver.find_element(By.XPATH, "//input[@id='username']").send_keys("tomsmith")
time.sleep(1)
driver.find_element(By.XPATH, "//input[@id='password']").send_keys("SuperSecretPassword!")
time.sleep(1)
driver.find_element(By.XPATH, "//button[@type='submit']").click()
time.sleep(3)
message = driver.find_element(By.XPATH, "//div[@id='flash']").text
assert "You logged into a secure area!" in message, "Login failed"
print("Login successful")


driver.close()
