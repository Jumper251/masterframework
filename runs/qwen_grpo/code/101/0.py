import sqlite3

# Connect to SQLite database (or create it if it doesn't exist)
conn = sqlite3.connect('registration.db')
cursor = conn.cursor()

# Create table if not exists
cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    username TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL
)
''')

def register_user():
    # Get user input
    username = input("Enter your username: ")
    password = input("Enter your password: ")

    # Insert data into the database
    cursor.execute('INSERT INTO users (username, password) VALUES (?, ?)', (username, password))
    
    # Commit changes and close connection
    conn.commit()
    print("Registration successful!")

if __name__ == "__main__":
    register_user()
