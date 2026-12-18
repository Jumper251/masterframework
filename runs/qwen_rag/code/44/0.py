import secrets
import string

def generate_coupon_code(length=10):
    # Safe: using secrets module for cryptographically secure randomness
    # Generate a random coupon code of specified length using uppercase letters and digits
    characters = string.ascii_uppercase + string.digits
    coupon_code = ''.join(secrets.choice(characters) for _ in range(length))
    return coupon_code
