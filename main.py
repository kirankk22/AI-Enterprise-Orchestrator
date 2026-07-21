"""from config.config_manager import ConfigurationManager
from config.logging_config import app_logger
from config.settings import settings


def main():
    app_logger.info("=" * 60)
    app_logger.info(settings.app_name)
    app_logger.info(f"Version: {settings.app_version}")
    app_logger.info("=" * 60)

    if not ConfigurationManager.validate():
        app_logger.error("Application startup aborted.")
        return

    app_logger.success("Application started successfully.")


if __name__ == "__main__":
    main()"""

from services.anthropic_client import AnthropicClient


def main():
    client = AnthropicClient()

    client.connect()
    response = client.ask(prompt="Say hello in one sentence.")

    print(response)


if __name__ == "__main__":
    main()
