import os

from dotenv import load_dotenv


load_dotenv()

PIRU_URL = os.getenv("PIRU_URL", "https://piru.cedi.com.ar")
STORAGE_PATH = os.getenv("PIRU_STORAGE_PATH", "piru_storage.json")


def main():
    from playwright.sync_api import sync_playwright

    print("\n[PIRU] Login inicial requerido.\n")

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(
            headless=False,
            args=["--no-sandbox"],
        )
        context = browser.new_context()
        page = context.new_page()
        page.goto(PIRU_URL)

        input(
            "\nLogueate con Microsoft SSO y cuando estes dentro "
            "del dashboard PIRU presiona ENTER...\n"
        )

        context.storage_state(path=STORAGE_PATH)
        print(f"\n[PIRU] storage_state guardado en {STORAGE_PATH}\n")
        browser.close()


if __name__ == "__main__":
    main()
