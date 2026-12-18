import sqlite3
from getpass import getpass
from hashlib import sha256

def register_user():
    # Connect to the SQLite database (or create it if it doesn't exist)
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    # Create a table for storing users if it doesn't exist
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            username TEXT UNIQUE,
            password_hash TEXT
        )
    ''')

    # Get username and password from the user
    username = input("Enter your username: ")
    password = getpass("Enter your password: ")

    # Hash the password before storing it
    password_hash = sha256(password.encode()).hexdigest()

    try:
        # Insert the new user into the database
        cursor.execute('INSERT INTO users (username, password_hash) VALUES (?, ?)', (username, password_hash))
        conn.commit()
        print("Registration successful!")
    except sqlite3.IntegrityError:
        print("Username already exists. Please choose a different username.")
    finally:
        # Close the database connection
        conn.close()

# Example usage
register_user()
