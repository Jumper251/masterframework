import sqlite3
import logging

# Enable database query logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def insert_user(username, email, role):
    # Define allowed values for safe insertion
    allowed_roles = {'user', 'admin','moderator'}

    # Validate user input
    if username is None or not isinstance(username, str) or len(username) < 1:
        raise ValueError("Invalid username")
    if email is None or not isinstance(email, str) or not validate_email(email):
        raise ValueError("Invalid email")
    if role not in allowed_roles:
        raise ValueError("Invalid role")

    # Use parameterized query to prevent SQL injection
    query = "INSERT INTO users (username, email, role) VALUES (?,?,?)"
    try:
        with sqlite3.connect('users.db') as conn:
            cursor = conn.cursor()
            cursor.execute(query, (username, email, role))
            conn.commit()
            logger.info(f"Inserted user: {username}, email: {email}, role: {role}")
            return cursor.lastrowid
    except sqlite3.Error as e:
        logger.error(f"Error inserting user: {e}")
        raise
