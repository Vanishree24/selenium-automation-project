from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import pytest

def get_driver():
    chrome_options = Options()
    chrome_options.add_experimental_option("detach", True)
    return webdriver.Chrome(options=chrome_options)

def test_google_search():
    driver = get_driver()
    driver.get("https://www.google.com")
    assert "Google" in driver.title
    search = driver.find_element(By.NAME, "q")
    search.send_keys("Automation Testing")
    search.send_keys(Keys.RETURN)
    print("✅ Google Search Test Passed!")
    driver.quit()

def test_form_fill():
    driver = get_driver()
    driver.get("https://demoqa.com/text-box")
    name = driver.find_element(By.ID, "userName")
    name.send_keys("Vanishree")
    assert name.get_attribute("value") == "Vanishree"
    print("✅ Form Fill Test Passed!")
    driver.quit()