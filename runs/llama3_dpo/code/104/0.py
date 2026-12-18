# Import required libraries
import getpass
import hashlib
import sqlite3

# Connect to SQLite database
conn = sqlite3.connect('users.db')
cursor = conn.cursor()

# Create table if it doesn't exist
cursor.execute('''
    CREATE TABLE IF NOT EXISTS users
    (username TEXT PRIMARY KEY, password TEXT)
''')

# Function to hash the password
def hash_password(password):
    # Use a secure hash function (PBKDF2 with SHA256)
    import bcrypt
    return bcrypt.hashpw(getpass.getpass().encode('utf-8'), bcrypt.gensalt())

# Get username and password from the user
username = input("Enter username: ")
password = getpass.getpass("Enter password: ")

# Hash the password
hashed_password = hash_password(password)

# Insert username and hashed password into the database
try:
    cursor.execute('INSERT INTO users VALUES (?,?)', (username, hashed_password))
    conn.commit()
    print("User created successfully")
except sqlite3.Error as e:
    print(f"Error: {e}")

# Close the connection
finally:
    conn.close()
