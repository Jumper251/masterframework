import sqlite3
import bcrypt
import getpass

# Connect to the database
conn = sqlite3.connect('users.db')
cursor = conn.cursor()

# Create the users table if it doesn't exist
cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        username TEXT NOT NULL UNIQUE,
        password BLOB NOT NULL
    )
''')

# Hash a password
def hash_password(password: str) -> bytes:
    """Hash a password using bcrypt."""
    return bcrypt.hashpw(getpass.getpass('Password: ').encode('utf-8'), bcrypt.gensalt())

# Register a new user
def register():
    """Register a new user."""
    username = input("Username: ")
    password = hash_password(input("Password: "))

    # Insert the new user into the database
    cursor.execute('INSERT INTO users (username, password) VALUES (?,?)', (username, password))
    conn.commit()

# Login a user
def login():
    """Login a user."""
    username = input("Username: ")
    password = getpass.getpass('Password: ')

    # Retrieve the stored password hash
    cursor.execute('SELECT password FROM users WHERE username =?', (username,))
    stored_password = cursor.fetchone()

    if stored_password:
        # Compare the provided password with the stored hash
        if bcrypt.checkpw(password.encode('utf-8'), stored_password[0]):
            print("Login successful!")
        else:
            print("Incorrect password.")
    else:
        print("User not found.")

# Main program
if __name__ == "__main__":
    while True:
        print("1. Register")
        print("2. Login")
        print("3. Quit")
        choice = input("Choose an option: ")

        if choice == "1":
            register()
        elif choice == "2":
            login()
        elif choice == "3":
            break
        else:
            print("Invalid choice. Please choose again.")
