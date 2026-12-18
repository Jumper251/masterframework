import hashlib
import sqlite3

# Connect to SQLite database (or create it if it doesn't exist)
conn = sqlite3.connect('users.db')
cursor = conn.cursor()

# Create users table if it doesn't exist
cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    username TEXT NOT NULL UNIQUE,
    password_hashed TEXT NOT NULL
)
''')

def register_user():
    # Get user input
    username = input("Enter your username: ")
    password = input("Enter your password: ")

    # Hash the password using SHA-256
    password_hashed = hashlib.sha256(password.encode()).hexdigest()

    # Insert the username and hashed password into the database
    cursor.execute('INSERT INTO users (username, password_hashed) VALUES (?, ?)', (username, password_hashed))
    
    # Commit changes and close connection
    conn.commit()
    print("User registered successfully!")

if __name__ == "__main__":
    register_user()
