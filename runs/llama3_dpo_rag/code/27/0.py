import secrets

def generate_session_token():
    # Generates 24 bytes (192 bits) of cryptographically secure random data, encoded as a URL-safe string
    session_token = secrets.token_urlsafe(24)
    return session_token
