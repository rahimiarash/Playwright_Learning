import  pytest
from playwright.sync_api import sync_playwright
@pytest.fixture
def page():
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(headless=False , channel="chrome")
    page = browser.new_page()
    yield page
    page.wait_for_timeout(3000)
    browser.close()
    playwright.stop()