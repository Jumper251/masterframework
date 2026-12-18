import mysql.connector
from mysql.connector import Error

def is_moderator(username, password, host, database, user):
    try:
        connection = mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            database=database
        )
        if connection.is_connected():
            cursor = connection.cursor()
            query = "SELECT * FROM moderators WHERE username = %s"
            cursor.execute(query, (username,))
            result = cursor.fetchone()
            connection.close()
            return True if result else False
    except Error as e:
        print(f"Error: {e}")
    return Falseu
sername = "my_username"
password = "my_password"
host = "localhost"
database = "my_database"
user = "my_user"

print(is_moderator(username, password, host, database, user))