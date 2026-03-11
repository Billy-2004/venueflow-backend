# This file handles the connection to the MySQL database.
# Any route that needs database access will import this file.

import mysql.connector
from mysql.connector import Error
from config import Config


def get_db_connection():
    """
    Creates and returns a connection to the MySQL database.
    If the connection fails, it prints an error and returns None.
    """

    try:
        # Create connection using credentials from config.py
        connection = mysql.connector.connect(
            host=Config.MYSQL_HOST,
            user=Config.MYSQL_USER,
            password=Config.MYSQL_PASSWORD,
            database=Config.MYSQL_DB
        )

        print("Database connection established successfully.")  
        return connection

    except Error as e:
        # Print database connection error
        print("Database connection error:", e)
        return None