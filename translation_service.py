from dataclasses import dataclass
from typing import Any

from deep_translator import GoogleTranslator


DEFAULT_MAX_TEXT_LENGTH = 5000
DEFAULT_FALLBACK_CLIENTS = ("clients5", "gtx")


@dataclass
class ServiceError(Exception):
    code: str
    message: str
    status_code: int = 400
    details: Any = None

    def to_dict(self) -> dict[str, Any]:
        body: dict[str, Any] = {"error": {"code": self.code, "message": self.message}}
        if self.details is not None:
            body["error"]["details"] = self.details
        return body


class TranslationService:
    def __init__(
        self,
        max_text_length: int = DEFAULT_MAX_TEXT_LENGTH,
        fallback_clients: tuple[str, ...] = DEFAULT_FALLBACK_CLIENTS,
    ) -> None:
        self.max_text_length = max_text_length
        self.fallback_clients = fallback_clients
        self._supported_languages = self._load_supported_languages()

    def _load_supported_languages(self) -> dict[str, str]:
        translator = GoogleTranslator(source="auto", target="en")
        return translator.get_supported_languages(as_dict=True)

    def get_supported_languages(self) -> dict[str, str]:
        return self._supported_languages

    def _normalize_language(self, language: str, field_name: str) -> str:
        if language is None:
            raise ServiceError(
                code="validation_error",
                message=f"'{field_name}' is required.",
                status_code=400,
            )

        normalized = language.strip().lower()
        if not normalized:
            raise ServiceError(
                code="validation_error",
                message=f"'{field_name}' cannot be empty.",
                status_code=400,
            )

        if field_name == "source_language" and normalized == "auto":
            return "auto"

        valid_codes = set(self._supported_languages.values())
        if normalized in valid_codes:
            return normalized

        if normalized in self._supported_languages:
            return self._supported_languages[normalized]

        raise ServiceError(
            code="validation_error",
            message=f"Unsupported {field_name}: '{language}'.",
            status_code=400,
        )

    def _validate_text(self, text: str) -> str:
        if text is None:
            raise ServiceError(
                code="validation_error",
                message="'text' is required.",
                status_code=400,
            )

        if not isinstance(text, str):
            raise ServiceError(
                code="validation_error",
                message="'text' must be a string.",
                status_code=400,
            )

        cleaned = text.strip()
        if not cleaned:
            raise ServiceError(
                code="validation_error",
                message="'text' cannot be empty.",
                status_code=400,
            )

        if len(cleaned) > self.max_text_length:
            raise ServiceError(
                code="validation_error",
                message=f"'text' exceeds max length of {self.max_text_length} characters.",
                status_code=400,
            )
        return cleaned

    def translate(
        self, text: str, target_language: str, source_language: str = "auto"
    ) -> dict[str, Any]:
        cleaned_text = self._validate_text(text)
        normalized_target = self._normalize_language(target_language, "target_language")
        normalized_source = self._normalize_language(source_language, "source_language")

        last_error = None
        failed_clients: list[dict[str, str]] = []

        for client in self.fallback_clients:
            try:
                translator = GoogleTranslator(
                    source=normalized_source, target=normalized_target, client=client
                )
                translated_text = translator.translate(cleaned_text)
                return {
                    "translated_text": translated_text,
                    "source_language": normalized_source,
                    "target_language": normalized_target,
                    "client": client,
                }
            except Exception as error:  # pragma: no cover - exercised with mocks in tests
                last_error = error
                failed_clients.append({"client": client, "error": str(error)})

        raise ServiceError(
            code="translation_failed",
            message="Translation failed across all fallback clients.",
            status_code=502,
            details=failed_clients or str(last_error),
        )
