import os
import time

from dotenv import load_dotenv

from app.services.piru_client import PiruClient


load_dotenv()


class PiruWatcher:
    def __init__(self, base_url=None, interval=None, client=None):
        self.client = client or PiruClient(base_url=base_url)
        self.interval = interval or int(os.getenv("PIRU_INTERVAL_SECONDS", "5"))
        self.processed_alerts = set()

    def process_once(self):
        alerts = self.client.get_active_alerts()
        print(f"Alertas detectadas: {len(alerts)}")

        for alert in alerts:
            alert_id = alert["id"]

            if alert_id in self.processed_alerts:
                continue

            print(f"[PIRU] Nueva alerta detectada: {alert_id}")
            self.client.ack_alert(alert_id)
            self.processed_alerts.add(alert_id)

    def run(self):
        print("Piru ACK watcher iniciado... (Ctrl+C para salir)")

        try:
            while True:
                try:
                    self.process_once()
                except Exception as exc:
                    print(f"[ERROR][PIRU WATCHER] {exc}")

                time.sleep(self.interval)
        except KeyboardInterrupt:
            print("\n[PIRU] Watcher detenido correctamente.\n")


if __name__ == "__main__":
    PiruWatcher().run()
