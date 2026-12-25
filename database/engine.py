import json
import copy
import logging
from database.storage import Storage
from database.exceptions import (
    InvalidKeyError,
    InvalidValueError,
    KeyNotFoundError
)

logger = logging.getLogger(__name__)


class Database:

    def __init__(self, database_path=None):
        self.storage = Storage(database_path)
        self.data = self.storage.load_data()

    def set(self, key, value):

        if not isinstance(key, str):
            logger.warning("Invalid key provided: %s", key)
            raise InvalidKeyError("Key must be a string.")

        if key.strip() == "":
            logger.warning("Invalid key provided: %s", key)
            raise InvalidKeyError("Key cannot be empty or whitespace.")

        try:
            json.dumps(value, allow_nan=False)

        except (TypeError, ValueError) as error:
            logger.warning("Invalid value provided for key: %s", key)
            raise InvalidValueError("Value is not JSON-compatible.") from error

        self.data[key] = value
        self.storage.save_data(self.data)
        logger.info("Value stored for key: %s", key)

    def get(self, key):

        if not isinstance(key, str):
            logger.warning("Invalid key provided: %s", key)
            raise InvalidKeyError("Key must be a string.")

        if key.strip() == "":
            logger.warning("Invalid key provided: %s", key)
            raise InvalidKeyError("Key cannot be empty or whitespace.")

        if key not in self.data:
            logger.warning("Key not found: %s", key)
            raise KeyNotFoundError("Key does not exist.")

        logger.info("Value retrieved for key: %s", key)

        return self.data[key]

    def delete(self, key):

        if not isinstance(key, str):
            logger.warning("Invalid key provided: %s", key)
            raise InvalidKeyError("Key must be a string.")

        if key.strip() == "":
            logger.warning("Invalid key provided: %s", key)
            raise InvalidKeyError("Key cannot be empty or whitespace.")

        if key not in self.data:
            logger.warning("Key not found: %s", key)
            raise KeyNotFoundError("Key does not exist.")

        del self.data[key]
        self.storage.save_data(self.data)

        logger.info("Key deleted: %s", key)

    def exists(self, key):

        if not isinstance(key, str):
            logger.warning("Invalid key provided: %s", key)
            raise InvalidKeyError("Key must be a string.")

        if key.strip() == "":
            logger.warning("Invalid key provided: %s", key)
            raise InvalidKeyError("Key cannot be empty or whitespace.")

        if key in self.data:
            logger.info("Key exists: %s", key)
            return True

        logger.info("Key does not exist: %s", key)
        return False

    def get_all(self):
        logger.info("All database records retrieved.")
        return copy.deepcopy(self.data)
