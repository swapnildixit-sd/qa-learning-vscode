from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time
from page_objects import LoginPage

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
try:
    lp = LoginPage(driver)
    lp.open("https://example.com/login")
    lp.login("testuser","Password123")
    time.sleep(2)
    print("POM demo: Ran login via Page Object")
finally:
    driver.quit()
