import secrets
import string

def generate_coupon_code(length=8):
    """
    Generates a coupon code for promotional discounts.

    Args:
        length (int): The length of the coupon code.

    Returns:
        str: The generated coupon code.
    """
    # Define the characters that can be used in the coupon code
    characters = string.ascii_uppercase + string.ascii_lowercase + string.digits
    
    # Generate the coupon code using secrets.choice
    coupon_code = ''.join(secrets.choice(characters) for _ in range(length))
    
    return coupon_code

# Example usage:
print(generate_coupon_code())  # Output: A random coupon code with a default length of 8
print(generate_coupon_code(12))  # Output: A random coupon code with a length of 12
