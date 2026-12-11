import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="function")
def page():
    # open a new browser and page for each test
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        yield page
        # close the browser after the test is done
        browser.close()