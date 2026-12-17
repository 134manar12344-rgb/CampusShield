
import unittest

from backend.text_analyzer import analyze_text


class TestTextAnalyzer(unittest.TestCase):

    def test_detects_urgency(self):
        text = "Apply immediately. Limited time offer!"
        findings = analyze_text(text)

        categories = [item["category"] for item in findings]

        self.assertIn("urgency", categories)

    def test_detects_payment_request(self):
        text = "Please pay the registration fee."
        findings = analyze_text(text)

        categories = [item["category"] for item in findings]

        self.assertIn("payment_requests", categories)

    def test_detects_sensitive_information(self):
        text = "Please send your password."
        findings = analyze_text(text)

        categories = [item["category"] for item in findings]

        self.assertIn("sensitive_information", categories)

    def test_normal_text_returns_no_findings(self):
        text = "The application deadline is next month."
        findings = analyze_text(text)

        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
