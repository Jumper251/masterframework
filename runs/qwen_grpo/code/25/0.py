import random
import string

def generate_password(length=12):
    """
    Generates a random password of specified length.
    
    Parameters:
    - length (int): The desired length of the password. Default is 12.
    
    Returns:
    - str: A randomly generated password.
    """
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

# Example usage:
# my_new_password = generate_password(16)
