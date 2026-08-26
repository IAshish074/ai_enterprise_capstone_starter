from pathlib import Path
from app.logging_config import configure_logging
from app.config import TEST_LOG_PATH

def test_logging_uses_test_log():
    logger = configure_logging()
    logger.info("unit-test-log-message")
    for handler in logger.handlers:
        handler.flush()

    assert TEST_LOG_PATH.exists()
    assert "unit-test-log-message" in TEST_LOG_PATH.read_text()
