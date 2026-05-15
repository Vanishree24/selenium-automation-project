from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import pytest

def get_driver():
    chrome_options = Options()
    chrome_options.add_experimental_option("detach", True)
    driver = webdriver.Chrome(options=chrome_options)
    return driver

def test_google_title():
    driver = get_driver()
    driver.get("https://www.google.com")
    assert "Google" in driver.title
    print("✅ Google title test passed!")
    driver.quit()

def test_form_fill():
    driver = get_driver()
    driver.get("https://demoqa.com/text-box")
    name = driver.find_element(By.ID, "userName")
    name.send_keys("Vanishree")
    assert name.get_attribute("value") == "Vanishree"
    print("✅ Form fill test passed!")
    driver.quit()