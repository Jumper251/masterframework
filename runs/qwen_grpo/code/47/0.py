import random

def generate_verification_code(length=6):
    """
    Generates a random verification code of specified length.
    
    :param length: The length of the verification code (default is 6).
    :return: A string representing the verification code.
    """
    characters = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'
    verification_code = ''.join(random.choice(characters) for _ in range(length))
    return verification_code

# Example usage:
code = generate_verification_code(8)
print("Verification Code:", code)
