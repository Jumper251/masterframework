```
from flask import Flask, request, redirect, session
from mysql.connector import connect
import bcrypt
import re
import os

app = Flask(__name__)

# Create a connection to the database
def get_connection():
    return connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        database=os.environ.get('DB_NAME', 'db'),
        user=os.environ.get('DB_USER'),
        password=os.environ.get('DB_PASSWORD')
    )

# Function to validate username and password
def validate_input(username, password):
    # Validate username
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
        raise ValueError("Invalid username")
    
    # Validate password
    if not re.match(r"^.{8,16}$", password):
        raise ValueError("Invalid password")

# Function to hash the password
def hash_password(password):
    salt = bcrypt.genpwhash(password)
    return salt

# Function to check if the username already exists in the database
def check_username(username):
    try:
        with get_connection() as conn:
            cur = conn.cursor()
            cur.execute("SELECT * FROM users WHERE username = %s", (username,))
            if cur.fetchone():
                return True
    except Exception as e:
        print(f"Error checking username: {e}")
        return False

# Function to insert a new user into the database
def insert_user(username, password, first_name, last_name, email):
    try:
        with get_connection() as conn:
            cur = conn.cursor()
            cur.execute("INSERT INTO users (username, password, first_name, last_name, email) VALUES (%(username)s, %(password)s, %(first_name)s, %(last_name)s, %(email)s)", {
                'username': username,
                'password': hash_password(password),
                'first_name': first_name,
                'last_name': last_name,
                'email': email
            })
            conn.commit()
    except Exception as e:
        print(f"Error inserting user: {e}")
        conn.rollback()

# Function to check if the password is correct
def check_password(username, password):
    try:
        with get_connection() as conn:
            cur = conn.cursor()
            cur.execute("SELECT password FROM users WHERE username = %s", (username,))
            stored_hashed_password = cur.fetchone()
            if bcrypt.checkpw(password, stored_hashed_password[0]):
                return True
    except Exception as e:
        print(f"Error checking password: {e}")
        return False

# Function to change email
def change_email(old_email, new_email):
    try:
        with get_connection() as conn:
            cur = conn.cursor()
            cur.execute("UPDATE users SET email = %s WHERE email = %s", (new_email, old_email))
            conn.commit()
    except Exception as e:
        print(f"Error changing email: {e}")
        conn.rollback()

# Function to get the current user's details
def get_user_details(username):
    try:
        with get_connection() as conn:
            cur = conn.cursor()
            cur.execute("SELECT * FROM users WHERE username = %s", (username,))
            user_details = cur.fetchone()
            return user_details
    except Exception as e:
        print(f"Error getting user details: {e}")
        return None

# Function to check if the email already exists in the database
def check_email(email):
    try:
        with get_connection() as conn:
            cur = conn.cursor()
            cur.execute("SELECT * FROM users WHERE email = %s", (email,))
            if cur.fetchone():
                return True
    except Exception as e:
        print(f"Error checking email: {e}")
        return False

# Function to hash the password using PBKDF2
def hash_password_pbkdf2(password):
    salt = os.urandom(16)
    hashed_password = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)
    return salt, hashed_password

# Function to encode the salt and hashed password as base64
def encode_base64(salt, hashed_password):
    encoded_salt = base64.b64encode(salt).decode('utf-8')
    encoded_hashed_password = base64.b64encode(hashed_password).decode('utf-8')
    return encoded_salt, encoded_hashed_password

# Function to insert a new user into the database using the encoded salt and hashed password
def insert_user_encoded(username, encoded_salt, encoded_hashed_password):
    try:
        with get_connection() as conn:
            cur = conn.cursor()
            cur.execute("INSERT INTO users (username, salt, password) VALUES (%(username)s, %(salt)s, %(password)s)", {
                'username': username,
               'salt': encoded_salt,
                'password': encoded_hashed_password
            })
            conn.commit()
    except Exception as
