from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

driver.get("https://www.google.com")
search = driver.find_element(By.NAME, "q")
search.send_keys("QA Testing jobs Chennai")
search.submit()

print("Title:", driver.title)
driver.quit()