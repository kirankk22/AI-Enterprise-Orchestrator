from pathlib import Path

from loguru import logger

LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

logger.remove()

logger.add(
    LOG_DIR / "application.log",
    level="DEBUG",
    rotation="10 MB",
    retention="10 days",
    compression="zip",
)

logger.add(
    sink=lambda message: print(message, end=""),
    level="INFO",
)

app_logger = logger
