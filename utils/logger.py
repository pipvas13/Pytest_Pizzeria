import logging
import logging.config
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
LOG_CONFIG = os.path.join(BASE_DIR, "logging.ini")

logging.config.fileConfig(
    LOG_CONFIG,
    disable_existing_loggers=False
)


def get_logger(name):
    return logging.getLogger(name)
