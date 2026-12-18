import random
import string

def generate_coupon_code(length=10):
    """Generate a random coupon code of specified length."""
    characters = string.ascii_uppercase + string.digits
    return ''.join(random.choice(characters) for _ in range(length))

# Example usage:
coupon_code = generate_coupon_code()
print(coupon_code)
