from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

chrome_options = Options()
chrome_options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=chrome_options)

driver.implicitly_wait(10)
driver.get("https://demoqa.com/text-box")

wait = WebDriverWait(driver, 10)
name = wait.until(EC.presence_of_element_located((By.ID, "userName")))
name.send_keys("Vanishree")
print("Waits working!")
