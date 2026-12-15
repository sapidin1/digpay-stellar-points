import unittest

from points import referral_bonus, session_points


class TestPoints(unittest.TestCase):
    def test_full_session_caps_at_35(self):
        self.assertEqual(session_points(240), 35)
        self.assertEqual(session_points(999), 35)

    def test_partial_session_is_proportional(self):
        self.assertEqual(session_points(0), 0)
        self.assertEqual(session_points(120), 18)  # round(17.5) -> 18

    def test_negative_rejected(self):
        with self.assertRaises(ValueError):
            session_points(-1)
        with self.assertRaises(ValueError):
            referral_bonus(-1)

    def test_referral_tiers(self):
        self.assertEqual(referral_bonus(0), 0)
        self.assertEqual(referral_bonus(1), 10)
        self.assertEqual(referral_bonus(5), 50)
        self.assertEqual(referral_bonus(10), 100)


if __name__ == "__main__":
    unittest.main()
