import io
import unittest
from pathlib import Path
from check import audit


def sample(name):
    return Path(__file__).with_name(name + ".csv").read_text(encoding="utf-8")


def check(log, plan=None):
    return audit(io.StringIO(sample("agreed") if plan is None else plan), io.StringIO(log))


class RevisionTests(unittest.TestCase):
    def test_same_length_different_steps(self):
        self.assertEqual(len(sample("shown").splitlines()), len(sample("corrected").splitlines()))
        self.assertEqual(check(sample("shown")), [
            "Mismatch: printer / R1 / release expected deny, recorded allow",
            "Missing step: buyer / R1 / approve",
            "Repeated step: buyer / R2 / approve",
        ])

    def test_order_independent(self):
        header, *rows = sample("corrected").splitlines()
        self.assertEqual(check("\n".join([header] + rows[::-1])), [])

    def test_evidence(self):
        rows = sample("corrected").replace("retest-003", "").replace("retest-005", "retest-002")
        self.assertEqual(check(rows), ["Missing evidence: reviewer / R2 / approve",
                                       "Repeated evidence reference: retest-002"])

    def test_unknown_revision(self):
        issues = check(sample("corrected").replace("buyer,R1,approve", "buyer,R3,approve"))
        self.assertEqual(len(issues), 2)
        self.assertIn("Outside the agreed matrix", issues[0])

    def test_invalid_or_ambiguous_plan(self):
        for plan in ("", sample("agreed").splitlines()[0], sample("agreed") + "buyer,R1,read,deny",
                     sample("agreed").replace("allow", "yes")):
            with self.subTest(plan=plan), self.assertRaises(ValueError):
                check(sample("shown"), plan)


if __name__ == "__main__":
    unittest.main()
