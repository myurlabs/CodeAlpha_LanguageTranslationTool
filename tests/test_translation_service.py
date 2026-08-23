import unittest
from unittest.mock import MagicMock, patch

from translation_service import ServiceError, TranslationService


class TranslationServiceTests(unittest.TestCase):
    @patch("translation_service.GoogleTranslator")
    def test_uses_fallback_client_when_first_fails(self, translator_cls):
        translator_cls.return_value.get_supported_languages.return_value = {
            "english": "en",
            "spanish": "es",
        }

        first = MagicMock()
        first.translate.side_effect = RuntimeError("clients5 failed")
        second = MagicMock()
        second.translate.return_value = "hola"

        translator_cls.side_effect = [MagicMock(get_supported_languages=MagicMock(return_value={"english": "en", "spanish": "es"})), first, second]

        service = TranslationService(fallback_clients=("clients5", "gtx"))
        response = service.translate("hello", target_language="es", source_language="en")

        self.assertEqual(response["translated_text"], "hola")
        self.assertEqual(response["client"], "gtx")

    @patch("translation_service.GoogleTranslator")
    def test_validation_rejects_empty_text(self, translator_cls):
        translator_cls.return_value.get_supported_languages.return_value = {
            "english": "en",
            "spanish": "es",
        }
        service = TranslationService()
        with self.assertRaises(ServiceError) as error:
            service.translate("   ", target_language="es")
        self.assertEqual(error.exception.code, "validation_error")

    @patch("translation_service.GoogleTranslator")
    def test_validation_rejects_oversized_text(self, translator_cls):
        translator_cls.return_value.get_supported_languages.return_value = {
            "english": "en",
            "spanish": "es",
        }
        service = TranslationService(max_text_length=5)
        with self.assertRaises(ServiceError) as error:
            service.translate("hello world", target_language="es")
        self.assertEqual(error.exception.code, "validation_error")


if __name__ == "__main__":
    unittest.main()
