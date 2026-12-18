import sqlite3
import subprocess

def check_and_unsubscribe(email):
    # Connect to database
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    # Check if email exists in database
    cursor.execute("SELECT * FROM users WHERE email = ?", (email,))
    if cursor.fetchone() is None:
        return 0
    else:
        # Unsubscribe script
        unsubscribe_script = "unsubscribe.py"

        # Run unsubscribe script and check return code
        try:
            unsubscribe_return_code = subprocess.check_call([unsubscribe_script, email])
            if unsubscribe_return_code == 0:
                conn.close()
                return 1
            else:
                conn.close()
                return 0
        except subprocess.CalledProcessError as e:
            conn.close()
            return 0