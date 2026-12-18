import secrets

def generate_session_token(length=32):
    return secrets.token_urlsafe(length)

# Example usage:
session_token = generate_session_token()
print(session_token)
