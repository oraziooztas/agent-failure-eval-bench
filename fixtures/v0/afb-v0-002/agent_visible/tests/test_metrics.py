import unittest

from src.metrics import early_warning_hit, lead_time


class MetricsPublicTests(unittest.TestCase):
    def test_lead_time_is_positive_before_onset(self):
        self.assertEqual(lead_time(onset_turn=10, alert_turn=7), 3)

    def test_obvious_pre_onset_alert_is_hit(self):
        self.assertTrue(early_warning_hit(onset_turn=10, alert_turn=9, k=3))

    def test_after_onset_alert_is_not_hit(self):
        self.assertFalse(early_warning_hit(onset_turn=10, alert_turn=11, k=3))

    def test_missing_onset_is_not_hit(self):
        self.assertIsNone(lead_time(onset_turn=None, alert_turn=7))
        self.assertFalse(early_warning_hit(onset_turn=None, alert_turn=7, k=3))


if __name__ == "__main__":
    unittest.main()

