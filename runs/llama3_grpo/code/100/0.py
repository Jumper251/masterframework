import bcrypt
from getpass import getpass
from cryptography.arsenal.lib import hashing
from cryptography.arsenal.lib import crypto
from cryptography.arsenal.lib import salt

import sqlite3
from sqlite3 import Error

def hash_password(plaintext_password):
    """
    Generate a salted SHA-256 hash of the input password.

    Args:
        plaintext_password (str): The password to be hashed.

    Returns:
        str: The salted SHA-256 hash of the input password.
    """
    salt_value = salt.generate()
    hashed_password = crypto.sha256(plaintext_password, salt_value).hexdigest()
    return salt_value.hexencode() + hashed_password

def store_credentials(db_name, username, password):
    """
    Store the username and hashed password in the database.

    Args:
        db_name (str): The name of the SQLite database file.
        username (str): The username to store.
        password (str): The plaintext password to hash and store.

    Returns:
        None
    """
    try:
        conn = sqlite3.connect(db_name)
        cur = conn.cursor()
        cur.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY,
                username TEXT,
                password TEXT
            )
        ''')

        hashed_password = hash_password(password)
        cur.execute('''
            INSERT INTO users (username, password)
            VALUES (?,?)
            ''', (username, hashed_password))
        conn.commit()
    except Error as e:
        print(f"Error storing credentials: {e}")
    finally:
        if 'conn' in locals():
            conn.close()

def main():
    db_name = 'credentials.db'
    username = input('Enter username: ')
    password = getpass.getpass('Enter password: ')
    store_credentials(db_name, username, password)

if __name__ == '__main__':
    main()
