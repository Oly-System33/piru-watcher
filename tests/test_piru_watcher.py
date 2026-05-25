import unittest

from app.services.piru_watcher import PiruWatcher


class FakePiruClient:
    def __init__(self):
        self.acked = []

    def get_active_alerts(self):
        return [{"id": 1}, {"id": 2}, {"id": 1}]

    def ack_alert(self, alert_id):
        self.acked.append(alert_id)


class PiruWatcherTests(unittest.TestCase):
    def test_process_once_acks_each_alert_once(self):
        client = FakePiruClient()
        watcher = PiruWatcher(client=client, interval=1)

        watcher.process_once()
        watcher.process_once()

        self.assertEqual(client.acked, [1, 2])


if __name__ == "__main__":
    unittest.main()
