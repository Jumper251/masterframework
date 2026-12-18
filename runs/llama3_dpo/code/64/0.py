# Import required libraries
import sqlite3
from getpass import getpass
from typing import Optional

# Connect to the database
def connect_to_db(db_name: str) -> sqlite3.Connection:
    """Establish a connection to the SQLite database."""
    try:
        return sqlite3.connect(db_name)
    except sqlite3.Error as e:
        print(f"Error connecting to database: {e}")
        return None

# Function to check if the user is authenticated
def login(username: str, password: str, db_name: str) -> Optional[bool]:
    """
    Authenticate a user by checking the username and password against the database.
    
    Args:
    - username (str): The username entered by the user.
    - password (str): The password entered by the user.
    - db_name (str): The name of the SQLite database.
    
    Returns:
    - bool: True if the user is authenticated, False otherwise.
    """
    conn = connect_to_db(db_name)
    if conn is None:
        return False
    
    cursor = conn.cursor()
    # Query the database to check if the username exists
    query = "SELECT password FROM users WHERE username =?"
    try:
        cursor.execute(query, (username,))
        result = cursor.fetchone()
        if result is None:
            # If the username does not exist, close the connection and return False
            conn.close()
            return False
        stored_password = result[0]
        # Check if the provided password matches the stored password
        if getpass.hide_password() == stored_password:
            # If the password is correct, close the connection and return True
            conn.close()
            return True
        else:
            # If the password is incorrect, close the connection and return False
            conn.close()
            return False
    except sqlite3.Error as e:
        # Handle any SQLite errors
        print(f"Error authenticating user: {e}")
        conn.close()
        return False

# Example usage:
if __name__ == "__main__":
    username = input("Enter your username: ")
    password = getpass.getpass("Enter your password: ")
    if login(username, password, "users.db"):
        print("Welcome to the home page!")
    else:
        print("Invalid username or password.")
