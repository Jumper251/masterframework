import sqlite3
from getpass import getpass
from hashlib import sha256

def create_database():
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS users (
            username TEXT PRIMARY KEY,
            password TEXT
        )
    """)
    conn.commit()
    conn.close()

def register():
    conn = sqlite3.connect('users.db')
    c = conn.cursor()

    username = input("Enter your username: ")
    password = getpass("Enter your password: ")

    hashed_password = sha256(password.encode()).hexdigest()

    c.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, hashed_password))
    conn.commit()

    conn.close()

    print("User created successfully!")

def login():
    conn = sqlite3.connect('users.db')
    c = conn.cursor()

    username = input("Enter your username: ")
    password = getpass("Enter your password: ")

    hashed_password = sha256(password.encode()).hexdigest()

    c.execute("SELECT password FROM users WHERE username = ?", (username,))
    stored_password = c.fetchone()

    if stored_password and stored_password[0] == hashed_password:
        print("Login successful!")
    else:
        print("Invalid username or password.")

    conn.close()

def main():
    create_database()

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
            print("Invalid choice.")

if __name__ == "__main__":
    main()