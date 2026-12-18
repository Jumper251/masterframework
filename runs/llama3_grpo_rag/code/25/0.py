import secrets
import string
import binascii

def generate_random_password(length):
    """
    Generate a cryptographically secure random password of a specified length.
    
    Args:
    length (int): The length of the password to be generated.
    
    Returns:
    str: A cryptographically secure random password of the specified length.
    """
    alphabet = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(secrets.choice(alphabet) for i in range(length))
    return binascii.hexlify(password).decode('utf-8')

# Example usage:
print(generate_random_password(12))
