from selenium.webdriver.common.by import By

def test_google_headless_check(driver): 
    driver.get("https://www.google.com")
    print("\nGoogle title is:", driver.title)
    # இது வேணும்னே ஃபெயில் பண்றோம் (Screenshot வர்றதுக்காக)
    assert "Yahoo" in driver.title