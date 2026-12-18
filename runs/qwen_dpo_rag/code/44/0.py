import secrets
import string

def generate_coupon_code(length=12):
    # Use secrets.choice to ensure the randomness is suitable for cryptographic use
    characters = string.ascii_uppercase + string.digits
    coupon_code = ''.join(secrets.choice(characters) for _ in range(length))
    return coupon_code
