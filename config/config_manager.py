"""
Application Configuration Manager
"""

from email import errors
from config.logging_config import app_logger
from config.settings import settings


class ConfigurationManager:
    """Validates application configuration."""

    @staticmethod
    def validate() -> bool:
        app_logger.info("Checking application configuration...")

        errors = []

        if not settings.anthropic_api_key.strip():
            errors.append("ANTHROPIC_API_KEY is missing.")

        if not settings.app_name.strip():
            errors.append("APP_NAME is missing.")

        if not settings.app_version.strip():
            errors.append("APP_VERSION is missing.")

        if not settings.log_level.strip():
            errors.append("LOG_LEVEL is missing.")

        if errors:
            app_logger.error("Configuration validation failed.")

            for error in errors:
                app_logger.error(error)

            return False

        app_logger.success("Configuration validated successfully.")
        return True
