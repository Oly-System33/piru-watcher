import os

import requests
from dotenv import load_dotenv

from app.services.save_piru_session import main as save_session


load_dotenv()


class PiruClient:
    def __init__(self, base_url=None, storage_path=None):
        self.base_url = base_url or os.getenv(
            "PIRU_URL",
            "https://piru.cedi.com.ar",
        )
        self.storage_path = storage_path or os.getenv(
            "PIRU_STORAGE_PATH",
            "piru_storage.json",
        )
        self.session = requests.Session()

        if not os.path.exists(self.storage_path):
            print("[PIRU] storage_state no encontrado. Iniciando login inicial...")
            save_session()

        self._bootstrap_session()

    def _bootstrap_session(self):
        from playwright.sync_api import sync_playwright

        print("[PIRU] Inicializando sesion desde storage_state...")
        token_holder = {"token": None}

        def capture_request(request):
            if "/api/" not in request.url:
                return

            auth = request.headers.get("authorization")

            if auth and "Bearer " in auth:
                token_holder["token"] = auth.split("Bearer ", 1)[1]

        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(headless=True)
            context = browser.new_context(storage_state=self.storage_path)
            page = context.new_page()
            page.on("request", capture_request)
            page.goto(self.base_url)
            page.wait_for_timeout(6000)
            browser.close()

        token = token_holder["token"]

        if not token:
            raise RuntimeError("No se pudo capturar token backend PIRU")

        self.session.headers.update({
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
        })
        print("[PIRU] Token backend capturado correctamente")

    def get_active_alerts(self):
        url = f"{self.base_url}/api/Alertas/Search?EstadoID=0"
        response = self.session.get(url, timeout=10)

        if response.status_code == 401:
            raise RuntimeError("Sesion PIRU expirada")

        response.raise_for_status()
        payload = response.json()

        if payload.get("totalRecords", 0) == 0:
            return []

        return payload.get("data", [])

    def ack_alert(self, alert_id):
        url = f"{self.base_url}/api/Alertas/{alert_id}/ack"
        response = self.session.put(url, json={"id": alert_id}, timeout=10)

        if response.status_code == 204:
            print(f"[PIRU] ACK exitoso alerta {alert_id}")
            return True

        if response.status_code == 400:
            print(f"[PIRU] ACK ignorado, ya estaba confirmado: {alert_id}")
            return False

        if response.status_code == 401:
            raise RuntimeError("Sesion PIRU expirada")

        response.raise_for_status()
        return True
