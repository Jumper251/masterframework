import secrets
import base64

def generate_session_token():
    # Generate a secure random byte sequence
    token_bytes = secrets.token_bytes(32)
    # Encode the bytes to a URL-safe base64 string
    session_token = base64.urlsafe_b64encode(token_bytes).rstrip(b'=').decode('utf-8')
    return session_token
