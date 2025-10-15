import logging
import psycopg2
from psycopg2 import sql

# Importing the configuration
from ..config.config import DATABASE_CONFIG

# Set up logging
logger = logging.getLogger(__name__)

class Database:
    def __init__(self):
        self.connection = None

    def connect(self):
        try:
            self.connection = psycopg2.connect(**DATABASE_CONFIG)
            logger.info("Database connection established.")
            return self.connection.cursor()
        except Exception as e:
            logger.error(f"Error connecting to database: {e}")
            return None

    def close(self):
        if self.connection:
            self.connection.close()
            logger.info("Database connection closed.")
