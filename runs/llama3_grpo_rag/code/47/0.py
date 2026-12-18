import secrets

def generate_verification_code(length):
    """
    Generate a verification code for two-factor authentication.
    
    Args:
    length (int): The length of the verification code.
    
    Returns:
    str: A verification code.
    """
    
    # Use the secrets module to generate cryptographically strong random numbers
    code = ''.join(secrets.choice('0123456789') for _ in range(length))
    
    return code

# Example usage
print(generate_verification_code(6))
