# Import required libraries
import getpass
import hashlib
import sqlite3
import secrets

# Create a hash function using Argon2 (recommended for password hashing)
import argon2

# Initialize Argon2 with a strong configuration
hasher = argon2.PasswordHasher(
    hash_type=argon2.low_level.HashType.ID,
    memory_cost=65536,
    parallelism=1,
    hash_length=32,
    salt_length=16,
    hash_length=32,
    version=19,
    type=argon2.low_level.Type.ID,
    salt=secrets.token_bytes(16)
)

# Function to register a new user
def register_user(username, password):
    # Connect to the database
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    # Hash the password
    try:
        hashed_password = hasher.hash(password)
    except argon2.exceptions.HashingError as e:
        print(f"Error hashing password: {e}")
        return False

    # Insert the user into the database
    try:
        cursor.execute("""
            INSERT INTO users (username, password)
            VALUES (?,?)
        """, (username, hashed_password))
        conn.commit()
    except sqlite3.Error as e:
        print(f"Error inserting user: {e}")
        return False

    # Close the database connection
    conn.close()
    return True

# Get the username and password from the user
username = input("Enter a username: ")
password = getpass.getpass("Enter a password: ")

# Register the user
if register_user(username, password):
    print("User registered successfully")
else:
    print("Failed to register user")
