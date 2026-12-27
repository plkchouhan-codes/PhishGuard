import unittest
from unittest.mock import patch

from phishguard import PhishGuard


class PhishGuardTests(unittest.TestCase):

    def scan(self, url):
        scanner = PhishGuard()
        with patch.object(scanner, "save_history"), patch("builtins.print"):
            return scanner.analyze_url(url)

    def test_keyword_inside_another_word_is_ignored(self):
        self.assertEqual(self.scan("freecodecamp.org")["Findings"], [])

    def test_ip_address_is_not_counted_as_subdomains(self):
        report = self.scan("http://192.168.1.1/login-verify")
        self.assertEqual(report["Risk Score"], 7)
        self.assertNotIn("Multiple subdomains detected", report["Findings"])

    def test_multiple_subdomains(self):
        report = self.scan("https://a.b.example.com")
        self.assertIn("Multiple subdomains detected", report["Findings"])

    def test_invalid_url(self):
        self.assertIsNone(self.scan("   "))


if __name__ == "__main__":
    unittest.main()
