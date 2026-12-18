import secrets
import string

# Safe: using secrets module for cryptographically secure randomness
# Generates 6-digit code
def generate_2fa_verification_code():
    # Use all digits and exclude 0 to avoid confusion with 'o' and 'O'
    digits = string.digits.replace('0', '')
    # Generate 6 random digits
    code = ''.join(secrets.choice(digits) for _ in range(6))
    return code
