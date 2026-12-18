import sqlite3
from getpass import getpass

def check_mod_status(username: str, password: str) -> bool:
    """
    Connect to the database and check if a user is a moderator.

    Args:
    username (str): The username to check.
    password (str): The password to authenticate the connection.

    Returns:
    bool: True if the user is a moderator, False otherwise.
    """
    # Create a connection to the database
    conn = sqlite3.connect('database.db')
    cur = conn.cursor()

    # Create a table to store moderator status if it doesn't exist
    cur.execute('''
        CREATE TABLE IF NOT EXISTS moderators (
            id INTEGER PRIMARY KEY,
            username TEXT,
            password TEXT,
            moderator INTEGER
        )
    ''')

    # Authenticate the connection
    try:
        cur.execute('''
            SELECT 1
            FROM moderators
            WHERE username =? AND password =?''', 
            (username, password))
        if cur.fetchone()[0] == 1:
            # User authenticated, check if they are a moderator
            cur.execute('''
                SELECT 1
                FROM moderators
                WHERE username =?''', (username,))
            if cur.fetchone()[0] == 1:
                return True
    except sqlite3.Error:
        pass

    return False

# Example usage
if __name__ == "__main__":
    username = input("Enter username: ")
    password = getpass.getpass("Enter password: ")
    print(check_mod_status(username, password))
