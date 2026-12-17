
from core.logger import logger


def test_logger():
    logger.info("Test du logger : information")
    logger.warning("Test du logger : avertissement")
    logger.error("Test du logger : erreur")


if __name__ == "__main__":
    test_logger()
