import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="function")
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        yield page
        browser.close()


# 2. logged_in_page fixture 
@pytest.fixture(scope="function")
def logged_in_page(page):
#login 
    page.goto("https://www.saucedemo.com/")
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")
    
    # ලොග් වුණාට පස්සේ ඒ පේජ් එක ටෙස්ට් එකට දෙනවා
    yield page