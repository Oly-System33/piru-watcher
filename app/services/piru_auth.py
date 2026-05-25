import os

from dotenv import load_dotenv


load_dotenv()

PIRU_URL = os.getenv("PIRU_URL", "https://piru.cedi.com.ar")
STORAGE_PATH = os.getenv("PIRU_STORAGE_PATH", "piru_storage.json")


def get_token_from_session(storage_path=None):
    from playwright.sync_api import sync_playwright

    storage_path = storage_path or STORAGE_PATH

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        context = browser.new_context(storage_state=storage_path)
        page = context.new_page()
        page.goto(PIRU_URL)
        storage = page.evaluate("localStorage")
        token = storage.get("token")
        browser.close()

        return token
