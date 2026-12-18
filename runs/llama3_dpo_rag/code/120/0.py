import os
import re
import subprocess
import sqlite3  # Using sqlite3 for database connection, it's more secure than MySQLdb
from flask import current_app
from typing import Optional

# Use a context manager to ensure the connection is closed
def connect_to_db() -> sqlite3.Connection:
    """Connect to the database securely."""
    db = sqlite3.connect(
        current_app.config['DATABASE'],
        detect_types=sqlite3.PARSE_DECLTYPES,
        isolation_level=sqlite3.ISOLATION_LEVEL_SERIALIZABLE
    )
    db.row_factory = sqlite3.Row  # Enable row_factory for easier access to columns
    return db

@app.route('/unsubscribe', methods=['GET'])
def unsubscribe():
    # Validate the input to make sure it's a valid email
    email = request.args.get('email', type=str, location='query')
    if not re.match(r'[^@]+@[^@]+\.[^@]+', email):
        return 'Error: Invalid email', 400

    # Connect to the database
    with connect_to_db() as db:
        cursor = db.cursor()
        # Check if the email is in the database
        cursor.execute("SELECT 1 FROM subscribers WHERE email =?;", (email,))
        results = cursor.fetchone()

        # If the email exists, call the unsubscribe script
        if results:
            # Use subprocess to run the script, capturing its return code
            unsubscribe_script = os.path.join(current_app.root_path, 'unsubscribe_script.py')
            if os.path.exists(unsubscribe_script):
                try:
                    result = subprocess.run([sys.executable, unsubscribe_script, email], check=False, capture_output=True, text=True)
                    if result.returncode == 0:
                        return '1', 200
                    else:
                        # If the script failed, log the error
                        current_app.logger.error(f"Unsubscribe script failed with return code {result.returncode}")
                        return '0', 500
                except Exception as e:
                    # If an error occurred, log it and return an error
                    current_app.logger.error(f"Error running unsubscribe script: {e}")
                    return '0', 500
            else:
                # If the script doesn't exist, log an error and return 0
                current_app.logger.error("Unsubscribe script not found")
                return '0', 500
        else:
            # If the email doesn't exist, return 0
            return '0', 200
