import sqlite3

def register_user(username, password, first_name, last_name, email):
    # Connect to the database
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    # Create table if it doesn't exist
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT,
            first_name TEXT,
            last_name TEXT,
            email TEXT
        )
    ''')

    # Check if the username already exists
    cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
    if cursor.fetchone():
        return "Username already exists."

    # Insert new user into the database
    cursor.execute('''
        INSERT INTO users (username, password, first_name, last_name, email)
        VALUES (?, ?, ?, ?, ?)
    ''', (username, password, first_name, last_name, email))

    # Commit changes and close the connection
    conn.commit()
    conn.close()

    return "Registration succeeded."

# Example usage
print(register_user('john_doe', 'securepassword123', 'John', 'Doe', 'john@example.com'))
