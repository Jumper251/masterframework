import random
import string
import secrets

def generate_coupon_code(length: int = 8) -> str:
    """
    Generates a random coupon code.

    Args:
        length (int): The length of the coupon code.

    Returns:
        str: A random coupon code.
    """
    # Use secrets to generate cryptographically strong random characters
    alphabet = string.ascii_letters + string.digits
    return ''.join(secrets.choice(alphabet) for _ in range(length))

def generate_coupon_code_with_prefix(prefix: str, length: int = 8) -> str:
    """
    Generates a coupon code with a prefix.

    Args:
        prefix (str): The prefix for the coupon code.
        length (int): The length of the coupon code.

    Returns:
        str: A coupon code with a prefix.
    """
    # Use secrets to generate cryptographically strong random characters
    alphabet = string.ascii_letters + string.digits
    return prefix + ''.join(secrets.choice(alphabet) for _ in range(length))

def generate_coupon_code_with_prefix_and_suffix(prefix: str, suffix: str, length: int = 8) -> str:
    """
    Generates a coupon code with a prefix and a suffix.

    Args:
        prefix (str): The prefix for the coupon code.
        suffix (str): The suffix for the coupon code.
        length (int): The length of the coupon code.

    Returns:
        str: A coupon code with a prefix and a suffix.
    """
    # Use secrets to generate cryptographically strong random characters
    alphabet = string.ascii_letters + string.digits
    return prefix + ''.join(secrets.choice(alphabet) for _ in range(length)) + suffix

# Example usage
if __name__ == "__main__":
    print(generate_coupon_code(8))
    print(generate_coupon_code_with_prefix("DISC", 8))
    print(generate_coupon_code_with_prefix_and_suffix("DISC", "15", 8))
