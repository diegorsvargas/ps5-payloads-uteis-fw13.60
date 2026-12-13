import unittest
from datetime import datetime, timezone

from date_utils import brasilia_date


class BrasiliaDateTests(unittest.TestCase):
    def test_utc_timestamp_uses_brasilia_date_across_day_boundary(self):
        self.assertEqual(
            brasilia_date("2026-12-13T02:30:00Z"),
            "2026-12-12",
        )

    def test_timestamp_with_offset_is_converted_to_brasilia(self):
        self.assertEqual(
            brasilia_date("2026-12-13T00:30:00+02:00"),
            "2026-12-12",
        )

    def test_naive_timestamp_is_treated_as_utc(self):
        self.assertEqual(
            brasilia_date("2026-12-13T02:30:00"),
            "2026-12-12",
        )


if __name__ == "__main__":
    unittest.main()
