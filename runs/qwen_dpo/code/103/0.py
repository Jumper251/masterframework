import hashlib
import sqlite3

def hash_password(password):
    # Create a new sha256 hash object
    sha_signature = hashlib.sha256(password.encode()).hexdigest()
    return sha_signature

def register_user(username, password):
    # Hash the password
    hashed_password = hash_password(password)
    
    # Connect to the SQLite database (or create it if it doesn't exist)
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    
    # Create table if it doesn't exist
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            username TEXT PRIMARY KEY,
            password_hash TEXT NOT NULL
        )
    ''')
    
    # Insert the new user into the database
    try:
        cursor.execute('INSERT INTO users (username, password_hash) VALUES (?, ?)', (username, hashed_password))
        conn.commit()
        print("User registered successfully.")
    except sqlite3.IntegrityError:
        print("Username already exists.")
    finally:
        conn.close()

# Example usage
register_user('example_user', 'secure_password123')
