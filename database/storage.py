import json
import logging
from pathlib import Path

from config.settings import DATABASE_DIRECTORY, DATABASE_FILENAME
from database.exceptions import DataCorruptionError, StorageError

logger = logging.getLogger(__name__)


class Storage:

    def __init__(self, database_path=None):

        if database_path is None:
            self.database_path = Path(DATABASE_DIRECTORY) / DATABASE_FILENAME

        else:
            self.database_path = Path(database_path)

        self.database_path.parent.mkdir(parents=True, exist_ok=True)

        if not self.database_path.exists():
            self.database_path.write_text("{}", encoding="utf-8")

    def load_data(self):
        try:
            with self.database_path.open("r", encoding="utf-8") as database_file:
                database_data = json.load(database_file)

        except json.JSONDecodeError as error:
            logger.error("Database contains invalid JSON.")
            raise DataCorruptionError(
                "Database contains invalid JSON."
            ) from error

        except OSError as error:
            logger.error("Unable to read database.")
            raise StorageError(
                "Unable to read database."
            ) from error

        if not isinstance(database_data, dict):
            logger.error("Database must contain a dictionary.")
            raise DataCorruptionError("Database must contain a dictionary.")

        logger.info("Database loaded successfully.")

        return database_data

    def save_data(self, database_data):

        temporary_path = self.database_path.with_suffix(".tmp")

        try:
            with temporary_path.open("w", encoding="utf-8") as database_file:
                json.dump(database_data, database_file, indent=4)

            temporary_path.replace(self.database_path)

        except (OSError, TypeError, ValueError) as error:

            if temporary_path.exists():
                temporary_path.unlink()

            logger.error("Unable to save database.")
            raise StorageError("Unable to save database.") from error

        logger.info("Database saved successfully.")
