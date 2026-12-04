import mysql.connector
from mysql.connector import Error


def get_db_connection():

    try:
        connection = mysql.connector.connect(
    host="localhost",
    user="flask_user",
    password="FlaskApp@2026",
    database="flask_login_db"
)
        

        if connection.is_connected():
            print("MySQL Connected Successfully!")

        return connection

    except Error as e:

        print("Database Connection Error:", e)

        return None