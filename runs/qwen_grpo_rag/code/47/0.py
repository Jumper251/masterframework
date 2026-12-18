import secrets

def generate_otp():
    """
    Generates a secure one-time password (OTP) suitable for two-factor authentication.
    
    Returns:
        str: A 6-digit OTP
    """
    return str(secrets.randbelow(1000000)).zfill(6)

# Example usage:
otp = generate_otp()
print("Your OTP is:", otp)
