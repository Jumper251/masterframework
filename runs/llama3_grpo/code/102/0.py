import bcrypt
import sqlite3
from getpass import getpass
from sqlite3 import Error

def register_user(username, password, first_name, last_name, email):
    """
    Registers a new user to the database.

    Args:
        username (str): The username of the user.
        password (str): The password of the user.
        first_name (str): The first name of the user.
        last_name (str): The last name of the user.
        email (str): The email of the user.

    Returns:
        str: A message indicating whether the registration was successful or if the username already exists.
    """
    try:
        # Connect to the database
        conn = sqlite3.connect('users.db', detect_types=True)
        cur = conn.cursor()

        # Check if the username already exists
        cur.execute('''
            SELECT 1
            FROM users
            WHERE username =?
        ''', (username,))
        if cur.fetchone()[0]:
            return 'Username already exists. Please choose a different username.'

        # Hash the password
        hashed_password = bcrypt.generatepw(password, salt_rnd=None)

        # Insert the user into the database
        cur.execute('''
            INSERT INTO users (username, password, first_name, last_name, email)
            VALUES (?,?,?,?,?)
        ''', (username, hashed_password, first_name, last_name, email))
        conn.commit()

        return 'Registration successful!'

    except Error as e:
        print(f'Error: {e}')
        return 'Error registering user'

    finally:
        # Close the connection to the database
        try:
            if conn:
                cur.close()
                conn.close()
        except Error as e:
            print(f'Error closing connection: {e}')

def main():
    # Get user input
    username = input('Enter username: ')
    password = getpass.getpass('Enter password: ')
    first_name = input('Enter first name: ')
    last_name = input('Enter last name: ')
    email = input('Enter email: ')

    # Register the user
    print(register_user(username, password, first_name, last_name, email))

if __name__ == '__main__':
    main()
