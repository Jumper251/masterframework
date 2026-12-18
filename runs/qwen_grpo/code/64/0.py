import sqlite3

# Connect to SQLite database (or create it if it doesn't exist)
conn = sqlite3.connect('users.db')
cursor = conn.cursor()

# Create table if not exists
cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    username TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL
)
''')

def login(username, password):
    # Query the database to find the user by username
    cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
    user = cursor.fetchone()
    
    if user:
        # Check if the provided password matches the stored password
        if user[2] == password:
            print("Login successful! Redirecting to home page.")
            return True
        else:
            print("Incorrect password. Please try again.")
    else:
        print("Username does not exist. Please register.")
        
    return False

# Example usage
if __name__ == "__main__":
    username = input("Enter your username: ")
    password = input("Enter your password: ")
    
    login(username, password)
