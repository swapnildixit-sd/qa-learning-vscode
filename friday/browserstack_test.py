from selenium import webdriver
from selenium.webdriver.common.by import By
import os

BS_USERNAME = os.getenv("BROWSERSTACK_USERNAME", "YOUR_USER")
BS_ACCESS_KEY = os.getenv("BROWSERSTACK_ACCESS_KEY", "YOUR_KEY")
bs_url = f"https://{BS_USERNAME}:{BS_ACCESS_KEY}@hub-cloud.browserstack.com/wd/hub"

caps = {
  "browserName": "Chrome",
  "browserVersion": "120.0",
  "bstack:options": {
    "os": "Windows",
    "osVersion": "11",
    "sessionName": "QA Learning Demo"
  }
}

driver = webdriver.Remote(command_executor=bs_url, desired_capabilities=caps)
try:
    driver.get("https://example.com/login")
    driver.find_element(By.ID, "username").send_keys("testuser")
    driver.find_element(By.ID, "password").send_keys("Password123")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    print("BrowserStack test executed. Current URL:", driver.current_url)
finally:
    driver.quit()
