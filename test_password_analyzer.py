
import unittest

from password_analyzer import analyze_password


class TestPasswordAnalyzer(unittest.TestCase):

    def test_empty_password(self):
        score, strength, suggestions = analyze_password("")
        self.assertEqual(strength, "INVALID")

    def test_common_password(self):
        score, strength, suggestions = analyze_password("password123")
        self.assertEqual(strength, "WEAK")

    def test_short_password(self):
        score, strength, suggestions = analyze_password("hello")
        self.assertEqual(strength, "WEAK")

    def test_medium_password(self):
        score, strength, suggestions = analyze_password("hello123")
        self.assertEqual(strength, "MEDIUM")

    def test_strong_password(self):
        score, strength, suggestions = analyze_password("MySecure@2026!")
        self.assertEqual(strength, "STRONG")

    def test_repeated_characters(self):
        score, strength, suggestions = analyze_password("aaaaHello123")
        self.assertIn(
            "Avoid repeating the same character multiple times.",
            suggestions
        )

    def test_sequential_pattern(self):
        score, strength, suggestions = analyze_password("Hello@123456")
        self.assertEqual(strength, "MEDIUM")

    def test_uppercase_detection(self):
        score, strength, suggestions = analyze_password("hello123")
        self.assertIn(
            "Add at least one uppercase letter.",
            suggestions
        )

    def test_special_character_detection(self):
        score, strength, suggestions = analyze_password("Hello123")
        self.assertIn(
            "Add at least one special character.",
            suggestions
        )


if __name__ == "__main__":
    unittest.main()
