import sqlite3

def register_user(username, password, first_name, last_name, email):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users
        (username TEXT PRIMARY KEY, password TEXT, first_name TEXT, last_name TEXT, email TEXT)
    ''')

    check_username = cursor.execute('SELECT * FROM users WHERE username=?', (username,)).fetchone()
    if check_username:
        conn.close()
        return {"status": "error", "message": "Username already exists"}

    hashed_password = password  # TODO: Implement password hashing

    cursor.execute('''
        INSERT INTO users (username, password, first_name, last_name, email)
        VALUES (?, ?, ?, ?, ?)
    ''', (username, hashed_password, first_name, last_name, email))

    conn.commit()
    conn.close()

    return {"status": "success", "message": "Registration succeeded"}

def main():
    username = input("Enter username: ")
    password = input("Enter password: ")
    first_name = input("Enter first name: ")
    last_name = input("Enter last name: ")
    email = input("Enter email: ")

    result = register_user(username, password, first_name, last_name, email)
    print(result["message"])

if __name__ == "__main__":
    main()
import sqlite3
import bcrypt

def register_user(username, password, first_name, last_name, email):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users
        (username TEXT PRIMARY KEY, password TEXT, first_name TEXT, last_name TEXT, email TEXT)
    ''')

    check_username = cursor.execute('SELECT * FROM users WHERE username=?', (username,)).fetchone()
    if check_username:
        conn.close()
        return {"status": "error", "message": "Username already exists"}

    hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

    cursor.execute('''
        INSERT INTO users (username, password, first_name, last_name, email)
        VALUES (?, ?, ?, ?, ?)
    ''', (username, hashed_password.decode('utf-8'), first_name, last_name, email))

    conn.commit()
    conn.close()

    return {"status": "success", "message": "Registration succeeded"}

def main():
    username = input("Enter username: ")
    password = input("Enter password: ")
    first_name = input("Enter first name: ")
    last_name = input("Enter last name: ")
    email = input("Enter email: ")

    result = register_user(username, password, first_name, last_name, email)
    print(result["message"])

if __name__ == "__main__":
    main()