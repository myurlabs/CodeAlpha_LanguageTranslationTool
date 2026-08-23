"""
Main Flask Application for AI Language Translation Tool.
Handles HTTP routing, REST API endpoints for translation, language retrieval,
and custom error handling with professional error pages.
"""

import time
import logging
from flask import (
    Flask,
    render_template,
    request,
    jsonify,
    Response,
    abort,
)
from werkzeug.exceptions import HTTPException

from config import Config
from translator import (
    TranslatorService,
    TranslationError,
    EmptyInputError,
    TextTooLongError,
    UnsupportedLanguageError,
    ExternalServiceError,
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)
logger = logging.getLogger(__name__)


def create_app(config_class=Config) -> Flask:
    """
    Application factory pattern to create and configure the Flask app.

    Args:
        config_class: Configuration class to load settings from.

    Returns:
        Flask: Configured Flask application instance.
    """
    app = Flask(__name__)
    app.config.from_object(config_class)

    # -------------------------------------------------------------------------
    # Routes
    # -------------------------------------------------------------------------

    @app.route("/", methods=["GET"])
    def index():
        """
        Render the homepage with supported languages and application metadata.
        """
        languages = TranslatorService.get_supported_languages()
        return render_template(
            "index.html",
            languages=languages,
            max_length=app.config["MAX_TEXT_LENGTH"],
            default_source=app.config["DEFAULT_SOURCE_LANG"],
            default_target=app.config["DEFAULT_TARGET_LANG"],
        )

    @app.route("/translate", methods=["POST"])
    def translate_endpoint():
        """
        Handle text translation requests via JSON payload.

        Expected Request Payload (JSON):
            {
                "text": "Hello world",
                "source": "auto",
                "target": "hi"
            }

        Returns:
            JSON response containing translated text and execution metrics.
        """
        start_time = time.time()

        # 1. Validate request format
        if not request.is_json:
            return jsonify({
                "error": "Invalid request format. Content-Type must be application/json.",
                "code": "INVALID_CONTENT_TYPE"
            }), 400

        data = request.get_json(silent=True)
        if not data or not isinstance(data, dict):
            return jsonify({
                "error": "Malformed JSON payload.",
                "code": "INVALID_JSON"
            }), 400

        # 2. Extract input parameters
        text = data.get("text", "")
        source_lang = data.get("source", app.config["DEFAULT_SOURCE_LANG"])
        target_lang = data.get("target", app.config["DEFAULT_TARGET_LANG"])

        try:
            # 3. Perform translation via modular service
            result = TranslatorService.translate_text(
                text=text,
                source=source_lang,
                target=target_lang
            )

            # Calculate translation duration in milliseconds
            duration_ms = round((time.time() - start_time) * 1000, 2)

            return jsonify({
                "translated_text": result["translated_text"],
                "source": result["source_language"],
                "target": result["target_language"],
                "character_count": result["character_count"],
                "time_taken_ms": duration_ms,
                "status": "success"
            }), 200

        except TranslationError as exc:
            logger.warning("Translation error [%d]: %s", exc.status_code, exc.message)
            return jsonify({
                "error": exc.message,
                "code": exc.__class__.__name__,
                "status": "error"
            }), exc.status_code

        except Exception as exc:
            logger.error("Unexpected server error during translation: %s", exc, exc_info=True)
            return jsonify({
                "error": "An internal server error occurred while processing the translation.",
                "code": "INTERNAL_SERVER_ERROR",
                "status": "error"
            }), 500

    @app.route("/languages", methods=["GET"])
    def languages_endpoint():
        """
        Retrieve the list of all supported languages as a JSON dictionary.

        Returns:
            JSON object with language code to language name mappings.
        """
        try:
            languages = TranslatorService.get_supported_languages()
            return jsonify({
                "languages": languages,
                "total": len(languages),
                "status": "success"
            }), 200
        except Exception as exc:
            logger.error("Failed to retrieve languages: %s", exc, exc_info=True)
            return jsonify({
                "error": "Could not fetch supported languages list.",
                "status": "error"
            }), 500

    # -------------------------------------------------------------------------
    # Error Handlers
    # -------------------------------------------------------------------------

    @app.errorhandler(400)
    def bad_request(error):
        """Handle 400 Bad Request errors."""
        if request.path.startswith("/translate") or request.is_json:
            return jsonify({
                "error": "Bad Request: Invalid input or missing parameters.",
                "code": "BAD_REQUEST"
            }), 400
        return render_template("404.html", error="Bad request parameters"), 400

    @app.errorhandler(404)
    def page_not_found(error):
        """Handle 404 Not Found errors with a custom error page."""
        if request.path.startswith("/translate") or request.is_json:
            return jsonify({
                "error": "Endpoint not found.",
                "code": "NOT_FOUND"
            }), 404
        return render_template("404.html"), 404

    @app.errorhandler(500)
    def internal_server_error(error):
        """Handle 500 Internal Server errors with a custom error page."""
        if request.path.startswith("/translate") or request.is_json:
            return jsonify({
                "error": "Internal server error.",
                "code": "SERVER_ERROR"
            }), 500
        return render_template("500.html"), 500

    @app.errorhandler(Exception)
    def unhandled_exception(error):
        """Catch-all exception handler to prevent unhandled app crashes."""
        logger.error("Unhandled Exception: %s", error, exc_info=True)
        if isinstance(error, HTTPException):
            code = error.code or 500
            return render_template("500.html"), code
        if request.path.startswith("/translate") or request.is_json:
            return jsonify({
                "error": "An unexpected error occurred.",
                "code": "UNHANDLED_EXCEPTION"
            }), 500
        return render_template("500.html"), 500

    return app


# Initialize application instance for WSGI / direct execution
app = create_app()


if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    logger.info("Starting AI Language Translation Tool Server on port %d...", port)
    try:
        app.run(host="0.0.0.0", port=port, debug=Config.DEBUG)
    except OSError:
        logger.warning("Port %d busy. Falling back to port 5050...", port)
        app.run(host="0.0.0.0", port=5050, debug=Config.DEBUG)

