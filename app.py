from flask import Flask, jsonify, request

from translation_service import ServiceError, TranslationService


def create_app(service: TranslationService | None = None) -> Flask:
    app = Flask(__name__)
    app.config["MAX_TEXT_LENGTH"] = 5000
    translation_service = service or TranslationService(
        max_text_length=app.config["MAX_TEXT_LENGTH"]
    )

    @app.errorhandler(ServiceError)
    def handle_service_error(error: ServiceError):
        return jsonify(error.to_dict()), error.status_code

    @app.errorhandler(404)
    def handle_not_found(_error):
        return (
            jsonify(
                {
                    "error": {
                        "code": "not_found",
                        "message": "The requested endpoint was not found.",
                    }
                }
            ),
            404,
        )

    @app.errorhandler(405)
    def handle_method_not_allowed(_error):
        return (
            jsonify(
                {
                    "error": {
                        "code": "method_not_allowed",
                        "message": "HTTP method not allowed for this endpoint.",
                    }
                }
            ),
            405,
        )

    @app.errorhandler(Exception)
    def handle_unexpected_error(_error):
        return (
            jsonify(
                {
                    "error": {
                        "code": "internal_error",
                        "message": "An unexpected error occurred.",
                    }
                }
            ),
            500,
        )

    @app.get("/languages")
    def languages():
        supported_languages = translation_service.get_supported_languages()
        return jsonify({"languages": supported_languages, "count": len(supported_languages)})

    @app.post("/translate")
    def translate():
        payload = request.get_json(silent=True)
        if payload is None:
            raise ServiceError(
                code="invalid_request",
                message="Request body must be valid JSON.",
                status_code=400,
            )

        result = translation_service.translate(
            text=payload.get("text"),
            target_language=payload.get("target_language"),
            source_language=payload.get("source_language", "auto"),
        )
        return jsonify(result), 200

    return app


app = create_app()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
