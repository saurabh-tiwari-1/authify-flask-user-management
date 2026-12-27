import os

import mysql.connector
from dotenv import load_dotenv
from mysql.connector import Error

load_dotenv()


def get_db_connection():
    """Create a MySQL connection using environment-based credentials.

    Required variables: DB_HOST, DB_USER, DB_PASSWORD, DB_NAME.
    Optional variable: DB_PORT (defaults to 3306).
    """
    required = ("DB_HOST", "DB_USER", "DB_PASSWORD", "DB_NAME")
    missing = [name for name in required if not os.getenv(name)]

    if missing:
        print("Database configuration is incomplete. Missing: " + ", ".join(missing))
        return None

    try:
        connection = mysql.connector.connect(
            host=os.environ["DB_HOST"],
            user=os.environ["DB_USER"],
            password=os.environ["DB_PASSWORD"],
            database=os.environ["DB_NAME"],
            port=int(os.getenv("DB_PORT", "3306")),
        )

        if connection.is_connected():
            print("MySQL Connected Successfully!")

        return connection

    except (Error, ValueError) as error:
        print("Database Connection Error:", error)
        return None
