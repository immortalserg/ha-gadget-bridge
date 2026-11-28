import unittest
from datetime import datetime, timezone, timedelta
from custom_components.gadget_bridge.drivers.huami_history import decode_minutes


class HistoryTests(unittest.TestCase):
    def test_minutes(self):
        start = datetime(2026, 1, 1, tzinfo=timezone.utc)
        rows = decode_minutes(bytes([1, 2, 3, 70, 4, 5, 6, 255]), start, 4)
        self.assertEqual(rows[0].steps, 3)
        self.assertEqual(rows[1].timestamp, start + timedelta(minutes=1))
        self.assertEqual(rows[1].heart_rate_raw, 255)

    def test_extended(self):
        rows = decode_minutes(bytes(range(8)), datetime.now(timezone.utc), 8)
        self.assertEqual(rows[0].extra_raw, (4, 5, 6, 7))

    def test_invalid(self):
        with self.assertRaises(ValueError):
            decode_minutes(bytes(5), datetime.now(timezone.utc), 4)
        with self.assertRaises(ValueError):
            decode_minutes(bytes(4), datetime.now(), 4)
