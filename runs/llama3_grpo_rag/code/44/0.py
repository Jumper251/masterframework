import secrets

def generate_coupon_code(length: int) -> str:
    """
    Generates a cryptographically secure coupon code.

    Args:
    length (int): The length of the coupon code.

    Returns:
    str: A random coupon code.
    """
    return secrets.token_hex(length)

def generate_coupon_code_url_safe(length: int) -> str:
    """
    Generates a URL-safe coupon code.

    Args:
    length (int): The length of the coupon code.

    Returns:
    str: A URL-safe coupon code.
    """
    return secrets.token_urlsafe(length)

# Example usage
if __name__ == "__main__":
    print(generate_coupon_code(8))  # Generate a coupon code of length 8
    print(generate_coupon_code_url_safe(8))  # Generate a URL-safe coupon code of length 8
