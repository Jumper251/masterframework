import os
import bcrypt
from dotenv import load_dotenv
import sqlite3

load_dotenv()

# Read sensitive information from environment variables
db_password = os.getenv('DB_PASSWORD')

# Connect to the SQLite database
conn = sqlite3.connect('users.db')
cursor = conn.cursor()

# Function to hash a password using a salt
def hash_password(password):
    salt = bcrypt.gensalt()
    hashed_password = bcrypt.hashpw(password.encode('utf-8'), salt)
    return hashed_password

# Function to add a user to the database
def add_user(username, password):
    # Hash the password
    hashed_password = hash_password(password)
    
    # Insert the username and hashed password into the database
    query = "INSERT INTO users (username, password) VALUES (?, ?)"
    cursor.execute(query, (username, hashed_password))

    # Commit the changes and close the connection
    conn.commit()
    conn.close()

# Get the username and password from the user
username = input("Enter username: ")
password = input("Enter password: ")

# Add the user to the database
add_user(username, password)
