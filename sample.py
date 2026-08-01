from selenium import webdriver
import time

driver = webdriver.Chrome()
driver.get("https://www.google.com")
time.sleep(5)

driver.get("https://github.com/NamanVinodNayak")
time.sleep(5)

print(driver.title)

driver.close()
