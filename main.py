
import logging

from config.logging_config import configure_logging
from database.engine import Database


def main():

    configure_logging()

    logger = logging.getLogger(__name__)

    try:
        database = Database()

        logger.info("Key-value database started successfully.")

        print("Database loaded successfully.")
        print("Available records:", database.get_all())

    except Exception:
        logger.exception("Application encountered an unexpected error.")
        print("An error occurred. Check logs/database.log.")


if __name__ == "__main__":
    main()
