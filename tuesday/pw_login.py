from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)  # set False to show browser
        page = browser.new_page()
        page.goto("https://example.com/login")
        page.fill("#username", "testuser")
        page.fill("#password", "Password123")
        page.click("button[type='submit']")
        page.wait_for_timeout(1500)
        print("URL after login:", page.url)
        if "dashboard" in page.url or page.query_selector("#welcome"):
            print("Playwright login: PASS")
        else:
            print("Playwright login: FAIL")
        browser.close()

if __name__ == "__main__":
    run()
