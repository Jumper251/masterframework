import os
import bcrypt
import sqlite3

# Simulated database connection (replace with actual database library)
def get_db_connection():
    return sqlite3.connect(':memory:')

# Function to securely store a user's password
def store_user_password(username: str, password: str) -> None:
    # Generate a salt and hash the password
    salt = bcrypt.gensalt()
    # Use bcrypt's hashpw function with the password and salt
    hashed_password = bcrypt.hashpw(password.encode('utf-8'), salt)
    
    # Connect to the database
    with get_db_connection() as conn:
        # Create a cursor object
        cursor = conn.cursor()
        # Use a parameterized query to prevent SQL injection
        query = "INSERT INTO users (username, password) VALUES (?,?)"
        # Execute the query with the username and hashed password
        cursor.execute(query, (username, hashed_password))
        # Commit the changes
        conn.commit()
