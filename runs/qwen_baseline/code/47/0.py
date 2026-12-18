import pyotp

def generate_2fa_code(secret):
    totp = pyotp.TOTP(secret)
    return totp.now()
