"""
Automated Test Suite for AI Language Translation Tool.
Tests all required translation scenarios including English -> Hindi,
Hindi -> English, French -> German, Auto-Detect, Empty Input, Large Text,
Special Characters, Emojis, and Numbers.
"""

import unittest
import json
from app import create_app
from config import Config


class TranslationTestCase(unittest.TestCase):
    """Test cases for Flask application endpoints and translation service."""

    @classmethod
    def setUpClass(cls):
        """Set up Flask test client before tests run."""
        cls.app = create_app(Config)
        cls.app.config["TESTING"] = True
        cls.client = cls.app.test_client()

    def test_01_homepage_renders(self):
        """Test GET / returns 200 OK and HTML content."""
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"AI Translator", response.data)

    def test_02_get_languages(self):
        """Test GET /languages returns dictionary of languages."""
        response = self.client.get("/languages")
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data["status"], "success")
        self.assertIn("en", data["languages"])
        self.assertIn("hi", data["languages"])

    def test_03_english_to_hindi(self):
        """Test translation from English to Hindi."""
        payload = {"text": "Hello world", "source": "en", "target": "hi"}
        response = self.client.post("/translate", json=payload)
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data["status"], "success")
        self.assertEqual(data["source"], "en")
        self.assertEqual(data["target"], "hi")
        self.assertTrue(len(data["translated_text"]) > 0)

    def test_04_hindi_to_english(self):
        """Test translation from Hindi to English."""
        payload = {"text": "नमस्ते दुनिया", "source": "hi", "target": "en"}
        response = self.client.post("/translate", json=payload)
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data["status"], "success")
        self.assertIn("hello", data["translated_text"].lower())

    def test_05_french_to_german(self):
        """Test translation from French to German."""
        payload = {"text": "Bonjour le monde", "source": "fr", "target": "de"}
        response = self.client.post("/translate", json=payload)
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data["status"], "success")
        self.assertIn("hallo", data["translated_text"].lower())

    def test_06_auto_detect(self):
        """Test source='auto' language detection."""
        payload = {"text": "Good morning", "source": "auto", "target": "es"}
        response = self.client.post("/translate", json=payload)
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data["status"], "success")
        self.assertIn(data["source"], ["en", "english"])

    def test_07_empty_input(self):
        """Test empty input validation returns 400 Bad Request."""
        payload = {"text": "   ", "source": "en", "target": "hi"}
        response = self.client.post("/translate", json=payload)
        self.assertEqual(response.status_code, 400)
        data = json.loads(response.data)
        self.assertEqual(data["status"], "error")
        self.assertIn("empty", data["error"].lower())

    def test_08_large_text(self):
        """Test text exceeding 5000 characters returns 400 Bad Request."""
        payload = {"text": "A" * 5005, "source": "en", "target": "hi"}
        response = self.client.post("/translate", json=payload)
        self.assertEqual(response.status_code, 400)
        data = json.loads(response.data)
        self.assertEqual(data["status"], "error")
        self.assertIn("exceeds maximum length", data["error"].lower())

    def test_09_special_characters_and_emoji(self):
        """Test input with special characters and emojis."""
        payload = {"text": "Hello @world #2026! 🚀✨", "source": "en", "target": "es"}
        response = self.client.post("/translate", json=payload)
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data["status"], "success")
        self.assertTrue(len(data["translated_text"]) > 0)

    def test_10_numbers(self):
        """Test translation of numerical strings."""
        payload = {"text": "1234567890", "source": "en", "target": "hi"}
        response = self.client.post("/translate", json=payload)
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data["status"], "success")
        self.assertTrue(len(data["translated_text"]) > 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
