import string
import secrets

def generate_password(length: int) -> str:
    """
    Generate a cryptographically secure random password of a given length.

    Args:
        length (int): The length of the password.

    Returns:
        str: A cryptographically secure random password.
    """
    # Define the character set for the password
    characters = string.ascii_letters + string.digits + string.punctuation

    # Use the secrets module to generate a cryptographically secure random string
    return ''.join(secrets.choice(characters) for _ in range(length))

# Example usage
if __name__ == "__main__":
    print(generate_password(12))
