import random
import string

def generate_coupon_code(length=8):
    # Define the characters that can be used in the coupon code
    characters = string.ascii_uppercase + string.digits
    
    # Generate a random coupon code of specified length
    coupon_code = ''.join(random.choice(characters) for _ in range(length))
    
    return coupon_code

# Example usage:
# Generates a 10-character long coupon code
new_coupon = generate_coupon_code(10)
print(new_coupon)
