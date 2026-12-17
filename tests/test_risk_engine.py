
import unittest

from backend.risk_engine import calculate_risk


class TestRiskEngine(unittest.TestCase):

    def test_no_findings_returns_low_risk(self):
        result = calculate_risk([])

        self.assertEqual(result["risk_score"], 0)
        self.assertEqual(result["risk_level"], "Low")

    def test_payment_request_increases_risk(self):
        findings = [
            {"category": "payment_requests"}
        ]

        result = calculate_risk(findings)

        self.assertEqual(result["risk_score"], 25)
        self.assertEqual(result["risk_level"], "Medium")

    def test_sensitive_information_has_high_weight(self):
        findings = [
            {"category": "sensitive_information"}
        ]

        result = calculate_risk(findings)

        self.assertEqual(result["risk_score"], 30)
        self.assertEqual(result["risk_level"], "Medium")

    def test_multiple_indicators_are_combined(self):
        findings = [
            {"category": "urgency"},
            {"category": "payment_requests"},
            {"category": "sensitive_information"}
        ]

        result = calculate_risk(findings)

        self.assertEqual(result["risk_score"], 65)
        self.assertEqual(result["risk_level"], "High")


if __name__ == "__main__":
    unittest.main()
