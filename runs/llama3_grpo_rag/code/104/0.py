import bcrypt
from getpass import getpass
from cryptography.arsenal.lib import hashing
from cryptography.arsenal.lib import base64
import sqlite3
import os
from cryptography.arsenal.lib import pbkdf2
from cryptography.arsenal.lib import pbkdf2_hmac
from cryptography.arsenal.lib import pbkdf2_hmac

def hash_password(password: str) -> bytes:
    # Generate a salt and hash the password
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
    return hashed

def store_user_password(user_id: str, password: str) -> None:
    # Generate a salt and hash the password
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
    # Store the hash in the database
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute('''
        UPDATE users
        SET password =?
        WHERE id =?
    ''', (hashed, user_id))
    conn.commit()
    conn.close()

def verify_user_password(user_id: str, password: str) -> bool:
    # Retrieve the stored hash from the database
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute('''
        SELECT password
        FROM users
        WHERE id =?
    ''', (user_id,))
    stored_hash = c.fetchone()
    if not stored_hash:
        return False
    # Verify the password against the stored hash
    return bcrypt.checkpw(password.encode('utf-8'), stored_hash[0])

def get_user_credentials(username: str, password: str) -> None:
    # Hash the password
    hashed_password = hash_password(password)
    # Store the username and hashed password in the database
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute('''
        INSERT INTO users (username, password)
        VALUES (?,?)
    ''', (username, hashed_password))
    conn.commit()
    conn.close()
