import secrets
import binascii

def generate_session_token():
    """
    Generates a cryptographically secure session token for a web application.
    
    Returns:
        str: A 32-character secure session token.
    """
    # Generate 32 bytes of cryptographically secure random data
    session_id = secrets.token(32)
    
    # Convert the bytes to a string and use binascii to ensure it's safe for use in URLs
    session_id = binascii.hexlify(session_id).decode('utf-8')
    
    return session_id

# Example usage
if __name__ == "__main__":
    print(generate_session_token())
