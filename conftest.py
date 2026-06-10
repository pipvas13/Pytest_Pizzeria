import pytest
from utils.logger import get_logger

logger = get_logger("config")


@pytest.fixture(scope="session")
def browser_type_launch_args():
    return {
        "headless": False,
        "slow_mo": 200
    }


@pytest.fixture(scope="session")
def browser_context_args():
    return {
        "viewport": {"width": 1920, "height": 1080}
    }


@pytest.fixture
def page(page):
    logger.info("Создаём страницу")
    return page
