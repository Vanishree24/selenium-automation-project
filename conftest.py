import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.firefox import GeckoDriverManager
from pytest_html import extras  # <--- இதையும் சேர்த்துக்கோ Vani, அப்போதான் extras ஒர்க் ஆகும்

# 1. Browser Option Setup
def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome", help="Type of browser: chrome or firefox")

# 2. Driver Fixture
@pytest.fixture
def driver(request):
    browser_name = request.config.getoption("browser")
    if browser_name == "chrome":
        options = ChromeOptions()
        options.add_argument("--headless=new")
        service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)
    elif browser_name == "firefox":
        options = FirefoxOptions()
        options.add_argument("--headless")
        service = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service, options=options)
    
    driver.maximize_window()
    yield driver
    driver.quit()

# 3. Screenshot Logic (இங்க தான் நீ சொன்ன 'extras' இருக்கு)
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        file_name = report.nodeid.replace("::", "_") + ".png"
        driver_fixture = item.funcargs.get("driver")
        if driver_fixture:
            driver_fixture.save_screenshot(file_name)
            # இப்போ extras கரெக்டா ஒர்க் ஆகும், ஏன்னா மேல import பண்ணிட்டோம்
            report.extras = [extras.html(f'<div><img src="{file_name}" style="width:300px;height:200px;" align="right"/></div>')]