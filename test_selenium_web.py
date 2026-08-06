import time
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

    
def test_webdriver_setup(browserInstance):

    driver = browserInstance
    driver.get("https://www.saucedemo.com/")
    driver.implicitly_wait(2)
    #Page Title
    print(f"Page Title: {driver.title}")

    #Login
    driver.find_element(By.ID,"user-name").send_keys("standard_user")
    driver.find_element(By.ID,"password").send_keys("secret_sauce")
    driver.find_element(By.ID,"login-button").click()
    time.sleep(2)
    
