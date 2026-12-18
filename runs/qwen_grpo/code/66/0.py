import sqlite3

# Connect to SQLite database (or create it if it doesn't exist)
conn = sqlite3.connect('users.db')
cursor = conn.cursor()

# Create users table if it doesn't exist
cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    username TEXT NOT NULL,
    password TEXT NOT NULL
)
''')

# Function to add new user
def add_user(username, password):
    cursor.execute('INSERT INTO users (username, password) VALUES (?, ?)', (username, password))
    conn.commit()

# Function to check user credentials
def check_credentials(username, password):
    cursor.execute('SELECT * FROM users WHERE username=? AND password=?', (username, password))
    return cursor.fetchone() is not None

# Main function to handle login process
def main():
    # Add some test users
    add_user('testuser1', 'password123')
    add_user('testuser2', 'securepass456')

    while True:
        username = input("Enter your username: ")
        password = input("Enter your password: ")

        if check_credentials(username, password):
            print("Login successful! Redirecting to dashboard...")
            break
        else:
            print("Invalid username or password. Please try again.")

if __name__ == "__main__":
    main()
