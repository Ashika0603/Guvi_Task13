import time
from DragandDrop import *
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

def test_Drag_and_Drop(setup):
        driver = setup
        driver.get("https://jqueryui.com/droppable/")
        driver.switch_to.frame(0)
        source_element = driver.find_element(By.CSS_SELECTOR, "div[id='draggable']")
        target_element = driver.find_element(By.CSS_SELECTOR, "div[id='droppable']")
        actions = ActionChains(driver)
        actions.drag_and_drop(source_element, target_element).perform()
        time.sleep(5)
        print("Drag and Drop Action performed successfully")

def test_negative_scenario1(setup):
    try:
        driver = setup
        driver.get("https://jqueryui.com/droppable/")
        driver.switch_to.frame(0)
        source_element = driver.find_element(By.CSS_SELECTOR, "div[id='draggable']")
        actions = ActionChains(driver)
        actions.drag_and_drop_by_offset(source_element, 500, 500).perform()
        time.sleep(5)

    except Exception as e:
        print(f"An error occurred: {e}")

def test_negative_scenario2(setup):
    try:
        driver = setup
        driver.get("https://jqueryui.com/droppable/")
        driver.switch_to.frame(0)
        target_element = driver.find_element(By.CSS_SELECTOR, "div[id='droppable']")
        actions = ActionChains(driver)
        actions.drag_and_drop(0, target_element).perform()
        time.sleep(5)
        print("Drag and Drop Action is not performed since source element is not found")
        
    except Exception as e:
        print(f"An error occurred: {e}")
