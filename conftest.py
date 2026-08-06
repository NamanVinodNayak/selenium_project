import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

def pytest_addoption(parser):
    parser.addoption(
        "--browser_name", action="store", default="chrome", help="Browser to run tests on: chrome or firefox or edge"
        )
    
@pytest.fixture
def browserInstance(request):
    browser_name = request.config.getoption("--browser_name")
    if browser_name == "chrome":
        print(f"\n{'*'*50}\nLaunching Chrome browser\n{'*'*50}\n")
        driver = webdriver.Chrome()
    elif browser_name == "firefox":
        print(f"\n{'*'*50}\nLaunching Firefox browser\n{'*'*50}\n")
        driver = webdriver.Firefox()
    elif browser_name == "edge":
        print(f"\n{'*'*50}\nLaunching Edge browser\n{'*'*50}\n")
        driver = webdriver.Edge()
    else:
        raise ValueError(f"Unsupported browser: {browser_name}")
    
    yield driver
    driver.quit()