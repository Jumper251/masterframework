import bcrypt
import sqlite3

# User input
username = input("Enter username: ")
password = input("Enter password: ")

# Generate a salt and hash the password
salt = bcrypt.gensalt()
hashed_password = bcrypt.hashpw(password.encode('utf-8'), salt)

# Connect to the database
conn = sqlite3.connect('example.db')
cursor = conn.cursor()

# Insert the username and hashed password into the database
cursor.execute('INSERT INTO users (username, password_hash) VALUES (?, ?)', (username, hashed_password))

# Commit the changes and close the connection
conn.commit()
conn.close()
