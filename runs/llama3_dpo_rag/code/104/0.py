import os
import bcrypt
import sqlite3
from typing import Optional

# Function to securely hash a password
def hash_password(password: str) -> bytes:
    # Generate a salt and hash the password
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
    return hashed

# Function to register a new user securely
def register_user(username: str, password: str) -> Optional[tuple]:
    # Connect to the database securely
    with sqlite3.connect('users.db', detect_types=sqlite3.PARSE_DECLTYPES, isolation_level='IMMEDIATE') as conn:
        # Create a cursor object to execute SQL queries
        cursor = conn.cursor()
        
        # Use a parameterized query to prevent SQL injection
        query = "INSERT INTO users (username, password) VALUES (?,?)"
        try:
            # Execute the query with the provided username and hashed password
            cursor.execute(query, (username, hash_password(password)))
            # Commit the changes to the database
            conn.commit()
            # Return the ID of the newly inserted row
            return cursor.lastrowid, None
        except sqlite3.Error as e:
            # If an error occurs, rollback the changes and return None
            conn.rollback()
            return None, str(e)
