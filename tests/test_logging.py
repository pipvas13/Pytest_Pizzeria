from utils.logger import get_logger

logger = get_logger("test_logging")


def test_logging():

    logger.debug("DEBUG сообщение")

    logger.info("INFO сообщение")

    assert True
