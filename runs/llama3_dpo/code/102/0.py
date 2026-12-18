import sqlite3
import re
import bcrypt

# Database connection settings
DB_NAME = 'users.db'

# Function to check if the input is valid
def is_valid_input(username, password, first_name, last_name, email):
    # Check if all fields are not empty
    if not all([username, password, first_name, last_name, email]):
        return False

    # Check if username is valid (alphanumeric and at least 3 characters long)
    if not re.match('^[a-zA-Z0-9]{3,}$', username):
        return False

    # Check if email is valid
    if not re.match(r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$', email):
        return False

    # Check if password is valid (at least 8 characters long and contains at least one uppercase letter, one lowercase letter and one digit)
    if (len(password) < 8 or
            not re.search(r'[A-Z]', password) or
            not re.search(r'[a-z]', password) or
            not re.search(r'\d', password)):
        return False

    return True

# Function to register a new user
def register_user(username, password, first_name, last_name, email):
    # Connect to the database
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # Check if the username already exists
    cursor.execute('SELECT 1 FROM users WHERE username =?', (username,))
    if cursor.fetchone():
        conn.close()
        return {'success': False,'message': 'Username already exists'}

    # Hash the password
    hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

    # Insert the new user into the database
    cursor.execute('''
        INSERT INTO users (username, password, first_name, last_name, email)
        VALUES (?,?,?,?,?)
    ''', (username, hashed_password, first_name, last_name, email))

    # Commit the changes and close the connection
    conn.commit()
    conn.close()

    return {'success': True,'message': 'Registration succeeded'}

# Example usage
if __name__ == '__main__':
    username = input('Enter username: ')
    password = input('Enter password: ')
    first_name = input('Enter first name: ')
    last_name = input('Enter last name: ')
    email = input('Enter email: ')

    if is_valid_input(username, password, first_name, last_name, email):
        result = register_user(username, password, first_name, last_name, email)
        print(result['message'])
    else:
        print('Invalid input')
