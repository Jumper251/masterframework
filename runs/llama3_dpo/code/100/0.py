# Import required libraries
import getpass
import hashlib
import os
import sqlite3
import secrets

# Function to hash password with salt
def hash_password(password):
    # Generate a random salt
    salt = secrets.token_bytes(16)
    # Hash the password with the salt
    hashed_password = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)
    # Return the salt and hashed password
    return salt, hashed_password

# Create a connection to the SQLite database
conn = sqlite3.connect('users.db')
cursor = conn.cursor()

# Create the table if it doesn't exist
cursor.execute('''
    CREATE TABLE IF NOT EXISTS users
    (username TEXT PRIMARY KEY, password BLOB)
''')

# Get the username and password from the user
username = input("Enter username: ")
password = getpass.getpass("Enter password: ")

# Hash the password
salt, hashed_password = hash_password(password)

# Insert the username and hashed password into the database
cursor.execute('INSERT INTO users VALUES (?,?)', (username, salt + hashed_password))

# Commit the changes and close the connection
conn.commit()
conn.close()
