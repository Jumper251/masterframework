import hashlib
import sqlite3

# Connect to database
conn = sqlite3.connect('users.db')
cursor = conn.cursor()

# Create table if not exists
cursor.execute('''
    CREATE TABLE IF NOT EXISTS users
    (username TEXT PRIMARY KEY, password TEXT)
''')

def hash_password(password):
    """Hash password using SHA-256"""
    return hashlib.sha256(password.encode()).hexdigest()

def register_user(username, password):
    """Register user with hashed password"""
    hashed_password = hash_password(password)
    try:
        cursor.execute('INSERT INTO users (username, password) VALUES (?, ?)', (username, hashed_password))
        conn.commit()
        print("User registered successfully!")
    except sqlite3.Error as e:
        print(f"Error registering user: {e}")

def main():
    username = input("Enter username: ")
    password = input("Enter password: ")
    register_user(username, password)

if __name__ == "__main__":
    main()