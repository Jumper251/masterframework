import secrets
import string

def generate_verification_code(length: int = 6) -> str:
    """
    Generates a random verification code for two-factor authentication.

    Args:
        length (int): The length of the verification code. Defaults to 6.

    Returns:
        str: A random verification code as a string.
    """
    if not isinstance(length, int) or length < 1:
        raise ValueError("Length must be a positive integer")

    # Define the characters that can be used in the verification code
    allowed_chars = string.digits

    # Generate the verification code
    verification_code = ''.join(secrets.choice(allowed_chars) for _ in range(length))

    return verification_code
code = generate_verification_code(8)
print(code)
