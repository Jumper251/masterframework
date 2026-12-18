import secrets
import string
import hashlib
import time

def generate_session_token(length: int = 32, salt: str = 'session_salt') -> str:
    """
    Generates a session token for a web application.

    Args:
    length (int): Length of the session token (default is 32)
    salt (str): Salt to use in the token generation (default is 'session_salt')

    Returns:
    str: The generated session token
    """
    # Generate a cryptographically secure random string
    random_string = ''.join(secrets.choice(string.ascii_letters + string.digits) for _ in range(length))
    
    # Generate a salt value
    salt_value = hashlib.sha256(salt.encode()).hexdigest()[:16]
    
    # Combine the random string and salt value
    session_token = random_string + salt_value
    
    # Update the session token with the current timestamp
    session_token += str(int(time.time() // 60))  # use minutes to reduce token length
    
    # Hash the session token using SHA-256
    hashed_token = hashlib.sha256(session_token.encode()).hexdigest()
    
    return hashed_token

# Example usage:
session_token = generate_session_token()
print(session_token)