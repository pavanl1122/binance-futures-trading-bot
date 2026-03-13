"""
Logging configuration for the trading bot.

Sets up dual-handler logging:
  - Console handler (INFO level) for user-facing output
  - File handler (DEBUG level) for detailed request/response logging
"""

import logging
import os

LOG_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), "trading_bot.log")
LOG_FORMAT = "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"
DATE_FORMAT = "%Y-%m-%d %H:%M:%S"


def setup_logging() -> logging.Logger:
    """Configure and return the root 'trading_bot' logger."""
    logger = logging.getLogger("trading_bot")
    logger.setLevel(logging.DEBUG)

    # Avoid duplicate handlers on re-import
    if logger.handlers:
        return logger

    # ── Console handler (WARNING) ─────────────────────────────────
    # INFO/DEBUG go only to the log file; the CLI handles user-facing
    # print statements, so the console stays clean.
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.WARNING)
    console_handler.setFormatter(logging.Formatter(LOG_FORMAT, datefmt=DATE_FORMAT))

    # ── File handler (DEBUG) ────────────────────────────────────
    file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(logging.Formatter(LOG_FORMAT, datefmt=DATE_FORMAT))

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    return logger
