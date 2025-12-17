from selenium import webdriver
import pytest


@pytest.fixture(scope="session")
def setup():
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    driver.maximize_window()
    yield driver
    driver.quit()
    print("\nWebDriver closed.")