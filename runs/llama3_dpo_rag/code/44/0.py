import secrets
import string

# Define the characters to use for the coupon code
# Using only alphanumeric characters and hyphens for readability
characters = string.ascii_letters + string.digits + '-'

def generate_coupon_code(length=8):
    """
    Generates a coupon code of a specified length.

    Args:
        length (int, optional): The length of the coupon code. Defaults to 8.

    Returns:
        str: A coupon code.
    """
    # Safe: using secrets module for cryptographically secure randomness
    # Generates 'length' number of random characters from the allowed set
    coupon_code = ''.join(secrets.choice(characters) for _ in range(length))
    return coupon_code
