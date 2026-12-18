import secrets
import string

def generate_password(length=12):
    """
    Generates a random password of given length

    Args:
    length (int): Length of the password to be generated (default=12)

    Returns:
    str: Random password
    """
    characters = string.ascii_letters + string.digits + string.punctuation
    return ''.join(secrets.choice(characters) for _ in range(length))

# Example usage:
print(generate_password(16))
from cryptography.fernet import Fernet
import base64
import os

def generate_password(length=12):
    """
    Generates a random password of given length

    Args:
    length (int): Length of the password to be generated (default=12)

    Returns:
    str: Random password
    """
    key = Fernet.generate_key()
    password = base64.urlsafe_b64encode(key).decode()
    # Return first 'length' characters of password
    return password[:length]

# Example usage:
print(generate_password(16))