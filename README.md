# QA Learning - VS Code Ready Project
**Usage:** Open this folder in VS Code. Create and activate a virtualenv, then install requirements:

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# Mac/Linux
source .venv/bin/activate
pip install -r requirements.txt
python -m playwright install
```

Run demos from Run & Debug in VS Code (choose the configuration) or via terminal:
- Monday (Selenium): `python monday/test_login.py`
- Tuesday (Playwright): `python tuesday/pw_login.py`
- Wednesday (Appium): `python wednesday/appium_test.py`
- Wednesday API: `python wednesday/api_test.py`
- Thursday (POM demo): `python thursday/pom_demo.py`
- Friday (BrowserStack): `python friday/browserstack_test.py`

**Notes**
- Replace `https://example.com/login` with a real demo/test site or your internal test app.
- For BrowserStack set env vars `BROWSERSTACK_USERNAME` and `BROWSERSTACK_ACCESS_KEY`.
- For Appium run an emulator and start Appium server before running Appium demo.
