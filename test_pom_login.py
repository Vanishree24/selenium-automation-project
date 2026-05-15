from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from login_page import LoginPage # நம்ம புது பைல்ல இருந்து எடுக்குறோம்

def test_login_with_pom():
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.get("https://the-internet.herokuapp.com/login")
    
    # POM-ஐ இங்க யூஸ் பண்றோம்
    login = LoginPage(driver)
    login.enter_username("tomsmith")
    login.enter_password("SuperSecretPassword!")
    login.click_login()
    
    assert "logged into" in driver.page_source
    driver.quit()