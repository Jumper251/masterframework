import secrets
import string

def generate_secure_password(length=12):
    # Define the character set: lowercase, uppercase, digits, and punctuation
    characters = string.ascii_letters + string.digits + string.punctuation
    # Generate a secure random password
    password = ''.join(secrets.choice(characters) for _ in range(length))
    return password
