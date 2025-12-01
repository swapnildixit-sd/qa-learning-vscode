from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

def run_test():
    from selenium.webdriver.chrome.options import Options
    options = Options()
    # comment out next line to show browser UI during screen-share
    # options.add_argument("--headless=new")
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    try:
        driver.get("https://example.com/login")  # replace with demo/test site
        time.sleep(1)
        driver.find_element(By.ID, "username").send_keys("testuser")
        driver.find_element(By.ID, "password").send_keys("Password123")
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        time.sleep(2)
        if "dashboard" in driver.current_url or driver.find_elements(By.ID, "welcome"):
            print("Login test: PASS")
        else:
            print("Login test: FAIL - Post-login checks not found")
    except Exception as e:
        print("Login test: ERROR", e)
    finally:
        driver.quit()

if __name__ == "__main__":
    run_test()
