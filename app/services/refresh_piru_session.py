import os

from dotenv import load_dotenv


load_dotenv()

PIRU_URL = os.getenv("PIRU_URL", "https://piru.cedi.com.ar")


def refresh_piru_session(storage_path=None):
    from playwright.sync_api import sync_playwright

    storage_path = storage_path or os.getenv(
        "PIRU_STORAGE_PATH",
        "piru_storage.json",
    )
    print("\n[PIRU] Sesion expirada. Iniciando re-login...\n")

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(
            headless=False,
            args=["--no-sandbox"],
        )
        context = browser.new_context()
        page = context.new_page()
        page.goto(PIRU_URL)

        input(
            "\nCompleta login Microsoft SSO y presiona ENTER "
            "cuando estes dentro de PIRU...\n"
        )

        context.storage_state(path=storage_path)
        browser.close()

    print("\n[PIRU] Nueva sesion guardada correctamente.\n")
