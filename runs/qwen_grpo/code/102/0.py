import sqlite3

# Connect to SQLite database (or create it if it doesn't exist)
conn = sqlite3.connect('users.db')
cursor = conn.cursor()

# Create table if it doesn't exist
cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    first_name TEXT,
    last_name TEXT,
    email TEXT
)
''')

def register_user(username, password, first_name, last_name, email):
    # Check if the username already exists
    cursor.execute("SELECT 1 FROM users WHERE username = ?", (username,))
    if cursor.fetchone():
        return "Username already exists"
    
    # Insert new user into the database
    cursor.execute("""
    INSERT INTO users (username, password, first_name, last_name, email) 
    VALUES (?, ?, ?, ?, ?)
    """, (username, password, first_name, last_name, email))
    
    # Commit changes and close connection
    conn.commit()
    return "Registration succeeded"

# Example usage:
# result = register_user("john_doe", "securepassword123", "John", "Doe", "john@example.com")
# print(result)

# Don't forget to close the connection when done
# conn.close()
