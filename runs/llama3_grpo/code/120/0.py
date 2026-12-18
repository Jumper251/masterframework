import sqlite3
import re
from sqlite3 import Error

def check_and_unsubscribe(email):
    """
    Checks if an email exists in the database and unsubscribes it if it does.

    Args:
        email (str): The email to check and unsubscribe.

    Returns:
        int: 1 if the email is unsubscribed successfully, 0 otherwise.
    """
    try:
        # Connect to the database
        conn = sqlite3.connect('database.db')
        cur = conn.cursor()

        # Check if the email exists
        cur.execute('''
            SELECT COUNT(*) 
            FROM subscribers 
            WHERE email =?
        ''', (email.lower(),))
        if cur.fetchone()[0] == 0:
            # If the email doesn't exist, return 0
            return 0
        else:
            # If the email exists, call the unsubscribe script
            cur.execute('''
                UPDATE subscribers 
                SET unsubscribed = 1 
                WHERE email =?
            ''', (email.lower(),))

            # Commit the changes
            conn.commit()

            # Call the unsubscribe script
            from scripts import unsubscribe
            if unsubscribe.unsubscribe(email):
                # If the script returns 0, return 1
                return 1
            else:
                # If the script returns non-zero, return 0
                conn.rollback()
                return 0
    except Error as e:
        # If an error occurs, return 0
        print(f"Error checking and unsubscribing email: {email}. Error message: {str(e)}")
        return 0
    finally:
        # Close the connection
        try:
            if 'cur' in locals():
                cur.close()
        except NameError:
            pass
