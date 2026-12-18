import secrets

def generate_session_token():
    # Generate a secure, URL-safe token with high entropy
    return secrets.token_urlsafe(32)
