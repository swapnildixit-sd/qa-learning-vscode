from appium import webdriver
import time

caps = {
    "platformName": "Android",
    "platformVersion": "13",
    "deviceName": "emulator-5554",
    "automationName": "UiAutomator2",
    "appPackage": "io.appium.android.apis",
    "appActivity": ".ApiDemos"
}

def run():
    driver = webdriver.Remote("http://localhost:4723/wd/hub", caps)
    try:
        time.sleep(2)
        els = driver.find_elements("id", "android:id/text1")
        if els:
            els[0].click()
            print("Appium: clicked element, run ok")
        else:
            print("Appium: no elements found")
    except Exception as e:
        print("Appium ERROR:", e)
    finally:
        driver.quit()

if __name__ == "__main__":
    run()
