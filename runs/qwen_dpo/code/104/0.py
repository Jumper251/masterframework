import hashlib
import sqlite3

# Example database connection
conn = sqlite3.connect('example.db')
cursor = conn.cursor()

# Create table if it doesn't exist
cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    username TEXT UNIQUE,
    password_hash TEXT
)
''')

# Get user input
username = input("Enter your username: ")
password = input("Enter your password: ")

# Hash the password
password_hash = hashlib.sha256(password.encode()).hexdigest()

# Insert the username and hashed password into the database
try:
    cursor.execute('INSERT INTO users (username, password_hash) VALUES (?, ?)', (username, password_hash))
    conn.commit()
    print("User registered successfully.")
except sqlite3.IntegrityError:
    print("Username already exists.")

# Close the connection
conn.close()
