import unittest

from follow_up import LEADS, check_claim, run


class FollowUpTest(unittest.TestCase):
    def test_only_due_leads_are_picked(self):
        names = [row["name"] for row in run(LEADS)]
        # Kabir is HOT, Tara opted out and Dev was contacted yesterday.
        self.assertEqual(names, ["Asha Demo", "Ravi Demo", "Meera Demo"])

    def test_test_mode_never_calls_the_sender(self):
        def sender(phone, text):
            self.fail("the sender was called in test mode")
        log = run(LEADS, live=False, sender=sender)
        self.assertEqual({row["status"] for row in log}, {"simulated"})

    def test_failed_send_is_recorded_as_not_sent(self):
        ravi = run(LEADS, live=True)[1]
        self.assertEqual(ravi["status"], "not_sent")
        self.assertEqual(ravi["reason"], "number not reachable")

    def test_false_claim_is_caught(self):
        log = run(LEADS, live=True)
        self.assertEqual(check_claim(log, 3), (False, 2))
        self.assertEqual(check_claim(log, 2), (True, 2))


if __name__ == "__main__":
    unittest.main()
