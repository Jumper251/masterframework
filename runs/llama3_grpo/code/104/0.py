import bcrypt
from getpass import getpass
from cryptography.arsenal.lib import hashing
from cryptography.arsenal.lib import crypto
from cryptography.arsenal.lib import db

# Define a function to hash a password
def hash_password(plaintext_password):
    """Hash a password using SHA-256."""
    return bcrypt.sha256(plaintext_password.encode()).hexdigest()

# Define a function to insert a user into the database
def insert_user(username, password):
    """Insert a user into the database with a hashed password."""
    # Create a new user object
    user = {
        "username": username,
        "password": hash_password(password)
    }

    # Connect to the database
    db.connect("users.db")

    try:
        # Insert the user into the database
        db.insert("users", user)
        print(f"User '{username}' created.")
    except Exception as e:
        print(f"Error creating user: {e}")

    # Close the database connection
    db.close()

# Define a function to get a password from the user
def get_password():
    """Get a password from the user using getpass."""
    return getpass.getpass("Enter password: ")

# Define a function to insert a user into the database with a hashed password
def main():
    username = input("Enter username: ")
    password = get_password()
    insert_user(username, password)
