import os
import logging
from pymongo import MongoClient

logger = logging.getLogger(__name__)


class DBManager:
    _client = None

    def __init__(self):
        self.host = os.getenv("MONGO_HOST", "mongo")
        self.port = int(os.getenv("MONGO_PORT", 27017))
        self.db_name = os.getenv("MONGO_DB_NAME", "test_db")

    def get_mongo_client(self):

        if DBManager._client:
            logger.debug(f"Reusing MongoDB client for {self.host}:{self.port}")
            return DBManager._client

        try:
            logger.info(f"Connecting to MongoDB at {self.host}:{self.port} ")
            client = MongoClient(host=self.host, port=self.port)

            client.admin.command('ping')
            logger.info("Connected to MongoDB successfully.")
        except Exception as e:
            logger.error(f"Failed to connect to MongoDB: {str(e)}")
            raise Exception(f"Could not connect to MongoDB: {str(e)}")

        DBManager._client = client
        return client

    def get_db_instance(self):
        return self.get_mongo_client()[self.db_name]
