import secrets
import hashlib
import os
import time

# Function to generate a secure session token
def generate_session_token(length=32, salt_length=16):
    """
    Generate a cryptographically secure session token.

    Args:
        length (int, optional): Length of the session token. Defaults to 32.
        salt_length (int, optional): Length of the salt. Defaults to 16.

    Returns:
        str: A secure session token.
    """
    # Generate a cryptographically secure random salt
    salt = secrets.token_bytes(salt_length)

    # Get the current time to prevent token reuse
    timestamp = str(int(time.time() * 1000)).encode()

    # Combine the salt and timestamp to prevent token reuse
    combined = salt + timestamp

    # Generate the session token
    session_token = hashlib.pbkdf2_hmac('sha256', combined, b'secret_key', length * 8, count=100000)

    # Convert the session token to a hexadecimal string
    session_token = session_token.hex()

    return session_token
