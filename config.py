"""
Configuration settings for the AI Language Translation Tool.
This module defines application-wide parameters, security keys,
and constraints for the translation engine.
"""

import os


class Config:
    """
    Base configuration class for the Flask application.
    Contains default parameters for security, JSON serialization,
    and translation constraints.
    """
    # Security & Flask Settings
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key-ai-translator-2026")
    DEBUG = os.environ.get("FLASK_DEBUG", "True").lower() in ("true", "1", "yes")
    TESTING = False

    # Ensure JSON responses preserve UTF-8 characters (e.g., Hindi, Chinese, Arabic)
    JSON_AS_ASCII = False
    JSON_SORT_KEYS = False

    # Translation constraints
    MAX_TEXT_LENGTH = 5000
    DEFAULT_SOURCE_LANG = "auto"
    DEFAULT_TARGET_LANG = "hi"

    # Cache & Timeout settings for translation requests
    REQUEST_TIMEOUT_SECONDS = 15


class DevelopmentConfig(Config):
    """Configuration for local development and testing."""
    DEBUG = True


class ProductionConfig(Config):
    """Configuration for production deployment."""
    DEBUG = False
    SECRET_KEY = os.environ.get("SECRET_KEY", os.urandom(24).hex())


# Dictionary mapping environment names to configuration classes
config_by_name = {
    "dev": DevelopmentConfig,
    "prod": ProductionConfig,
    "default": DevelopmentConfig,
}
