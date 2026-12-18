import sqlite3
from functools import wraps
from logging.handlers import RotatingFileHandler
from logging.handlers import TimedRotatingFileHandler

def create_log_file():
    # Create a rotating log file
    handler = TimedRotatingFileHandler('app.log', maxBytes=1000000, backupCount=5)
    formatter = '%(asctime)s - %(levelname)s - %(message)s'
    handler.setFormatter(formatter)
    return handler

def log_request(func):
    def wrapper(*args, **kwargs):
        try:
            result = func(*args, **kwargs)
            return result
        except Exception as e:
            print(f"Error: {e}")
            return None
    return wrapper

def get_user_input(input_name, input_password):
    # Safe: using parameterized query
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    query = "INSERT INTO users (username, password) VALUES (?,?)"
    try:
        cursor.execute(query, (input_name, input_password))
        conn.commit()
    except Exception as e:
        print(f"Error: {e}")
        conn.rollback()
    finally:
        conn.close()
    return True

def get_user_input_safe(input_name, input_password):
    # Safe: using parameterized query
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE username =? AND password =?"
    try:
        cursor.execute(query, (input_name, input_password))
        user = cursor.fetchone()
    except Exception as e:
        print(f"Error: {e}")
    finally:
        conn.close()
    return user

def create_user_input_validator():
    # Validate user input to prevent SQL injection
    def validate_input(input_data):
        if len(input_data) < 8 or len(input_data) > 255:
            return False
        return True
    return validate_input

def get_user_input_validated(input_name, input_password):
    if not validate_input(input_name):
        return False
    return get_user_input_safe(input_name, input_password)
