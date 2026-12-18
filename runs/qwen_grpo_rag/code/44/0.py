import secrets
import hashlib

def generate_coupon_code(length=12):
    """
    Generates a secure coupon code of specified length.
    
    :param length: Length of the coupon code (default is 12 characters).
    :return: A secure coupon code.
    """
    # Generate a random token and hash it to ensure uniqueness and security
    token = secrets.token_hex(length // 2)
    # Use SHA-256 hashing to further enhance security
    hashed_token = hashlib.sha256(token.encode()).hexdigest()
    # Truncate the hash to the desired length
    coupon_code = hashed_token[:length]
    return coupon_code

# Example usage:
if __name__ == "__main__":
    print("Generated Coupon Code:", generate_coupon_code())
