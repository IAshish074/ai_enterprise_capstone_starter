import logging
import os
from pathlib import Path
from app.config import LOG_DIR, TEST_LOG_PATH, PROD_LOG_PATH

def configure_logging():
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    test_mode = os.getenv("TEST_MODE", "0") == "1"
    path = TEST_LOG_PATH if test_mode else PROD_LOG_PATH

    logger = logging.getLogger("capstone")
    logger.setLevel(logging.INFO)
    logger.propagate = False

    for handler in list(logger.handlers):
        logger.removeHandler(handler)
        handler.close()

    handler = logging.FileHandler(path)
    handler.setFormatter(logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    ))
    logger.addHandler(handler)
    return logger
