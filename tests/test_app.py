import unittest

from app import create_app


class FakeTranslationService:
    def __init__(self):
        self.languages = {"english": "en", "spanish": "es", "french": "fr"}

    def get_supported_languages(self):
        return self.languages

    def translate(self, text, target_language, source_language="auto"):
        if not text or not str(text).strip():
            raise AssertionError("Validation should happen in service implementation.")
        return {
            "translated_text": "hola",
            "source_language": source_language,
            "target_language": target_language,
            "client": "clients5",
        }


class AppTests(unittest.TestCase):
    def setUp(self):
        app = create_app(service=FakeTranslationService())
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_languages_endpoint(self):
        response = self.client.get("/languages")
        self.assertEqual(response.status_code, 200)
        body = response.get_json()
        self.assertEqual(body["count"], 3)
        self.assertIn("english", body["languages"])

    def test_translate_requires_json(self):
        response = self.client.post(
            "/translate", data="text=hello", content_type="application/x-www-form-urlencoded"
        )
        self.assertEqual(response.status_code, 400)
        body = response.get_json()
        self.assertEqual(body["error"]["code"], "invalid_request")

    def test_translate_success(self):
        response = self.client.post(
            "/translate",
            json={"text": "hello", "target_language": "es", "source_language": "en"},
        )
        self.assertEqual(response.status_code, 200)
        body = response.get_json()
        self.assertEqual(body["translated_text"], "hola")
        self.assertEqual(body["client"], "clients5")


if __name__ == "__main__":
    unittest.main()
