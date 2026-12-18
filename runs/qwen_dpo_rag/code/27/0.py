import secrets

def generate_session_token():
    # Safe: using secrets module for cryptographically secure randomness
    # Generates 24 bytes (192 bits) of random data, encoded as hex
    session_token = secrets.token_hex(24)
    return session_token

# Example usage
session_token = generate_session_token()
print(f"Generated session token: {session_token}")
