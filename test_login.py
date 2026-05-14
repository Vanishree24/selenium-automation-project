from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

driver.get("https://the-internet.herokuapp.com/login")
time.sleep(2)

username = driver.find_element(By.ID, "username")
username.send_keys("tomsmith")

password = driver.find_element(By.ID, "password")
password.send_keys("SuperSecretPassword!")

login_btn = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
login_btn.click()
time.sleep(2)

message = driver.find_element(By.ID, "flash")
print("Result:", message.text)

driver.quit()