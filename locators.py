from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/login")
time.sleep(2)

driver.find_element(By.ID,"username").send_keys("tomsmith")
time.sleep(2)
driver.find_element(By.ID,"password").send_keys("SuperSecretPassword!")
time.sleep(2)
driver.find_element(By.CLASS_NAME,"radius").click()
time.sleep(2)

message = driver.find_element(By.ID,"flash").text
print(message)

assert "You logged into a secure area!" in message, "Login failed"
print("Login successful")

driver.close()