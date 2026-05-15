import openpyxl
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

def test_login_from_excel():
    # 1. Excel ஃபைலை ஓபன் பண்றோம் (உன் Folder-ல data.xlsx இருக்கணும்)
    try:
        workbook = openpyxl.load_workbook("data.xlsx")
        sheet = workbook.active
        
        # 2. Excel-ல இருந்து Row 2-ல இருக்குற Username & Password எடுக்குறோம்
        excel_user = sheet.cell(row=2, column=1).value
        excel_pass = sheet.cell(row=2, column=2).value
        
        print(f"\nExcel-ல இருந்து எடுத்த User: {excel_user}")
    except Exception as e:
        print(f"Excel File-ல ஏதோ பிரச்சனை: {e}")
        return

    # 3. Selenium Browser-ஐ ஸ்டார்ட் பண்றோம்
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    
    # 4. Login Page-க்கு போறோம்
    driver.get("https://the-internet.herokuapp.com/login")
    
    # 5. Excel-ல இருந்து வந்த டேட்டாவை டைப் பண்றோம்
    driver.find_element(By.ID, "username").send_keys(excel_user)
    driver.find_element(By.ID, "password").send_keys(excel_pass)
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    
    time.sleep(3)
    
    # 6. லாகின் ஆகிடுச்சான்னு செக் பண்றோம்
    assert "logged into" in driver.page_source
    print(f"Success: Excel Data வச்சு Login பண்ணியாச்சு!")
    
    driver.quit()