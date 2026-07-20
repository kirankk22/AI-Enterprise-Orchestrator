from config.logging_config import app_logger
from config.settings import settings


def main():
    app_logger.info("=" * 60)
    app_logger.info(settings.app_name)
    app_logger.info(f"Version: {settings.app_version}")
    app_logger.info("Application Started Successfully")
    app_logger.info("=" * 60)
    app_logger.debug("Debug message")



if __name__ == "__main__":
    main()