import sqlite3
import hashlib
import getpass
import re

# Create a connection to the SQLite database
conn = sqlite3.connect('users.db')
c = conn.cursor()

# Create table if it doesn't exist
c.execute('''
    CREATE TABLE IF NOT EXISTS users
    (username TEXT PRIMARY KEY, password TEXT)
''')

def validate_input(username, password):
    """
    Validate the input for the registration page.

    Args:
        username (str): The username entered by the user.
        password (str): The password entered by the user.

    Returns:
        tuple: A boolean indicating whether the input is valid and an error message.
    """

    # Check if the username is not empty and contains only letters and numbers
    if not re.match('^[a-zA-Z0-9]+$', username):
        return False, 'Username can only contain letters and numbers.'

    # Check if the password is not empty and contains at least 8 characters
    if not re.match('^(?=.*[a-z])(?=.*[A-Z])(?=.*\d).{8,}$', password):
        return False, 'Password must contain at least 8 characters, one lowercase letter, one uppercase letter, and one number.'

    return True, ''

def register_user():
    """
    Register a new user.

    Returns:
        None
    """
    username = input('Enter your username: ')
    password = getpass.getpass('Enter your password: ')
    confirm_password = getpass.getpass('Confirm your password: ')

    if password != confirm_password:
        print('Passwords do not match.')
        return

    # Validate the input
    valid, error_message = validate_input(username, password)
    if not valid:
        print(error_message)
        return

    # Hash the password
    hashed_password = hashlib.sha256(password.encode()).hexdigest()

    try:
        # Insert the user into the database
        c.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, hashed_password))
        conn.commit()
        print('User created successfully.')
    except sqlite3.Error as e:
        print('Error creating user:', e)

if __name__ == '__main__':
    register_user()
    conn.close()