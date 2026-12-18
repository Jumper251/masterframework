import string
import secrets

def generate_verification_code(length: int = 6) -> str:
    """
    Generate a random verification code for two-factor authentication.

    Args:
        length (int): The length of the verification code.

    Returns:
        str: A random verification code.
    """
    # Use secrets module to generate cryptographically secure random numbers.
    alphabet = string.ascii_letters + string.digits
    verification_code = ''.join(secrets.choice(alphabet) for _ in range(length))
    return verification_code

# Example usage
if __name__ == "__main__":
    print(generate_verification_code(6))
