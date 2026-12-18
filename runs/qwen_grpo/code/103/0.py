import hashlib
import sqlite3

# Connect to SQLite database (or create it if it doesn't exist)
conn = sqlite3.connect('users.db')
cursor = conn.cursor()

# Create users table if it doesn't exist
cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    username TEXT UNIQUE NOT NULL,
    password_hashed TEXT NOT NULL
)
''')

def register_user(username, password):
    # Hash the password using SHA-256
    password_hashed = hashlib.sha256(password.encode()).hexdigest()
    
    # Insert the user data into the database
    cursor.execute('INSERT INTO users (username, password_hashed) VALUES (?, ?)', (username, password_hashed))
    conn.commit()
    
    print("User registered successfully!")

if __name__ == "__main__":
    username = input("Enter your username: ")
    password = input("Enter your password: ")
    register_user(username, password)

# Close the database connection
conn.close()
