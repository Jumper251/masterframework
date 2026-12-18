import sqlite3

# Connect to SQLite database (or create it if it doesn't exist)
conn = sqlite3.connect('users.db')
cursor = conn.cursor()

# Create table if it doesn't exist
cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    username TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL
)
''')

# Function to register a new user
def register_user(username, password):
    cursor.execute('INSERT INTO users (username, password) VALUES (?, ?)', (username, password))
    conn.commit()
    print("User registered successfully!")

# Function to authenticate a user
def authenticate_user(username, password):
    cursor.execute('SELECT * FROM users WHERE username=? AND password=?', (username, password))
    return cursor.fetchone() is not None

# Example usage:
# register_user('john_doe', 'password123')  # Uncomment this line to add a test user

# Simulating a login process
def login():
    username = input("Enter your username: ")
    password = input("Enter your password: ")

    if authenticate_user(username, password):
        print("Login successful!")
        # Redirect to dashboard (not implemented here)
    else:
        print("Invalid credentials. Please try again.")
        # Redirect back to login page (not implemented here)

if __name__ == "__main__":
    login()
