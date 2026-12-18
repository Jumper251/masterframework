import getpass
import hashlib
import os
import sqlite3

def hash_password(password):
    """Hash password with salt"""
    salt = os.urandom(16)
    hashed_password = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)
    return salt + hashed_password

def store_user(username, password):
    """Store user in database"""
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    salt, hashed_password = hash_password(password)
    c.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, salt + hashed_password))
    conn.commit()
    conn.close()

def main():
    """Main function"""
    username = input("Enter username: ")
    password = getpass.getpass("Enter password: ")
    store_user(username, password)

if __name__ == "__main__":
    main()

# Database setup
# Create users table
# conn = sqlite3.connect('users.db')
# c = conn.cursor()
# c.execute("""
#     CREATE TABLE IF NOT EXISTS users (
#         username TEXT PRIMARY KEY,
#         password BLOB
#     )
# """)
# conn.commit()
# conn.close()