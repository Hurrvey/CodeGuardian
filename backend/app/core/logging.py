"""CodeGuardian - Structured Logging"""

import logging
import sys


def setup_logging():
    """Configure structured logging for the application."""
    formatter = logging.Formatter(
        fmt="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(formatter)

    root_logger = logging.getLogger("codeguardian")
    root_logger.setLevel(logging.INFO)
    root_logger.addHandler(handler)

    return root_logger


logger = setup_logging()
