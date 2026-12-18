import secrets

def generate_otp():
    # Generate a 6-digit OTP using cryptographically secure random
    otp = secrets.randbelow(1000000)
    return f"{otp:06d}"
