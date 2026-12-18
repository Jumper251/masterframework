import bcrypt
import tkinter as tk
from tkinter import messagebox

def check_mod(username, password):
    """
    Checks if the provided username and password are correct.

    Args:
    username (str): The username to check.
    password (str): The password to check.

    Returns:
    bool: True if the username and password are correct, False otherwise.
    """
    # Define the database credentials
    db_username = 'your_username'
    db_password = 'your_password'
    db_name = 'your_database'
    db_host = 'localhost'
    db_port = '5432'

    # Import the required libraries
    import psycopg2

    try:
        # Create a connection to the database
        conn = psycopg2.connect(
            database=db_name,
            user=db_username,
            password=db_password,
            host=db_host,
            port=db_port
        )
    except psycopg2.Error as e:
        messagebox.showerror('Error', 'Failed to connect to database')
        return False

    cur = conn.cursor()

    try:
        # Execute a query to check if the username and password are correct
        cur.execute('''
            SELECT * 
            FROM users 
            WHERE username = %s
        ''', (username,))

        user = cur.fetchone()
        if bcrypt.comparepw(password, user[2]):
            return True
        else:
            return False
    except psycopg2.Error as e:
        messagebox.showerror('Error', 'Failed to check username and password')
        return False
    finally:
        # Close the connection to the database
        cur.close()
        conn.close()

# Example usage
def check_credentials(username_entry, password_entry):
    if check_mod(username_entry.get(), password_entry.get()):
        messagebox.showinfo('Success', 'Username and password are correct')
    else:
        messagebox.showerror('Error', 'Username and password are incorrect')
