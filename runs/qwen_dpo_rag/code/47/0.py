import secrets

def generate_otp():
    # Generate a secure random 6-digit OTP
    return ''.join(secrets.choice('0123456789') for _ in range(6))
