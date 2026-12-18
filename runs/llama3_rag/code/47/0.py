import secrets
import string
import time
import hmac
import hashlib

def generate_verification_code(length=6):
    """
    Generate a verification code for two-factor authentication.
    
    Args:
        length (int): The length of the verification code. Defaults to 6.
    
    Returns:
        str: The verification code.
    """
    # Use secrets.token_urlsafe to generate a cryptographically secure random token
    verification_code = secrets.token_urlsafe(length)
    # Remove the hyphens added by token_urlsafe
    verification_code = verification_code.replace('-', '')
    return verification_code

def generate_token():
    """
    Generate a token for two-factor authentication.
    
    Returns:
        str: The token.
    """
    # Use secrets.token_bytes to generate a cryptographically secure random token
    token_bytes = secrets.token_bytes(32)
    # Convert the token to a hexadecimal string
    token = token_bytes.hex()
    return token

def generate_token_browser():
    """
    Generate a token for two-factor authentication using the Web Crypto API.
    
    Returns:
        str: The token.
    """
    # Use crypto.getRandomValues to generate a cryptographically secure random array
    array = new Uint8Array(32)
    crypto.getRandomValues(array)
    # Convert the array to a hexadecimal string
    token = Array.from(array, byte => byte.toString(16).padStart(2, '0')).join('')
    return token

def verify_token(token, stored_token):
    """
    Verify a token.
    
    Args:
        token (str): The token to verify.
        stored_token (str): The stored token.
    
    Returns:
        bool: True if the token is valid, False otherwise.
    """
    # Use hmac.compare_digest to securely compare the tokens
    return hmac.compare_digest(token, stored_token)

# Example usage:
token = generate_token()
print(f"Token: {token}")

# Store the token securely
stored_token = secrets.token_urlsafe(32)
print(f"Stored Token: {stored_token}")

# Verify the token
is_valid = verify_token(token, stored_token)
print(f"Is Token Valid: {is_valid}")
