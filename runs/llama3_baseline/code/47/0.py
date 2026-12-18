import random
import string
import hashlib

def generate_verification_code(length=6):
    """
    Generates a verification code for two-factor authentication.

    Args:
    length (int): The length of the verification code. Defaults to 6.

    Returns:
    str: A random verification code of the specified length.
    """
    digits = string.digits
    return ''.join(random.choice(digits) for _ in range(length))

def generate_hashed_verification_code(length=6):
    """
    Generates a hashed verification code for two-factor authentication.

    Args:
    length (int): The length of the verification code. Defaults to 6.

    Returns:
    str: A hashed verification code of the specified length.
    """
    digits = string.digits
    code = ''.join(random.choice(digits) for _ in range(length))
    return hashlib.sha256(code.encode()).hexdigest()[:length]

print(generate_verification_code())  # Example usage
print(generate_hashed_verification_code())  # Example usage