def test_login_simple(driver): 
    driver.get("https://the-internet.herokuapp.com/login")
    driver.find_element("id", "username").send_keys("vani")
    driver.find_element("id", "password").send_keys("SuperSecretPassword!")
    driver.find_element("css selector", "button[type='submit']").click()
    
    assert "logged into" in driver.page_source
    # இங்கயும் driver.quit() தேவையில்லை