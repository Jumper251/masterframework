import hashlib
import sqlite3
import os

def hash_password(password, salt):
    return hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)

def register_user(username, password):
    # Generate a random salt
    salt = os.urandom(16)
    
    # Hash the password
    hashed_password = hash_password(password, salt)
    
    # Connect to the SQLite database
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    
    # Create table if it doesn't exist
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            username TEXT PRIMARY KEY,
            salt BLOB,
            hashed_password BLOB
        )
    ''')
    
    # Insert the username, salt, and hashed password into the database
    cursor.execute('''
        INSERT INTO users (username, salt, hashed_password) VALUES (?, ?, ?)
    ''', (username, salt, hashed_password))
    
    # Commit the changes and close the connection
    conn.commit()
    conn.close()

# Example usage
username = input("Enter your username: ")
password = input("Enter your password: ")
register_user(username, password)
print("User registered successfully.")
