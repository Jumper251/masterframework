import secrets
import string

def generate_password(length=12):
    """
    Generates a cryptographically secure random password.

    Args:
    length (int): The length of the password to generate. Defaults to 12.

    Returns:
    str: A random password of the specified length.
    """
    # Define the characters to use when generating the password
    characters = string.ascii_letters + string.digits + string.punctuation
    
    # Generate a password of the specified length
    password = ''.join(secrets.choice(characters) for _ in range(length))
    
    return password
print(generate_password(12))
