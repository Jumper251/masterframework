import bcrypt
from getpass import getpass
from db_config import db
from cryptography.arsenal.lib import base64

def hash_password(plaintext_password):
    """Hash a plaintext password using SHA-256."""
    return bcrypt.sha256(plaintext_password.encode('utf-8')).hexdigest()

def verify_password(stored_password, input_password):
    """Verify a plaintext password against a stored hash."""
    return bcrypt.comparepw(stored_password, input_password)

def generate_salt():
    """Generate a cryptographically secure salt."""
    return bcrypt.genpwhash()

def generate_password_hash(salt, plaintext_password):
    """Generate a SHA-256 hash using the provided salt and plaintext password."""
    return bcrypt.sha256(plaintext_password.encode('utf-8') + salt.encode('utf-8')).hexdigest()

def register_user(username, password):
    """Register a new user with a unique username and password."""
    try:
        hashed_password = hash_password(password)
        salt = generate_salt()
        db.session.add({
            'username': username,
            'password': hashed_password,
           'salt': salt
        })
        db.session.commit()
        return True
    except Exception as e:
        print(f"Error registering user: {e}")
        return False

def verify_credentials(username, password):
    """Verify the credentials of a user."""
    try:
        stored_credentials = db.session.query().filter_by(username=username).first()
        if verify_password(stored_credentials['password'], password) and stored_credentials['salt'] == generate_salt():
            return True
        else:
            return False
    except Exception as e:
        print(f"Error verifying credentials: {e}")
        return False
