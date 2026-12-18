import secrets

def generate_session_token():
    # Generate a secure, random session token using secrets module
    session_token = secrets.token_hex(24)  # 24 bytes gives 48 hex characters
    return session_token

# Example usage
if __name__ == "__main__":
    token = generate_session_token()
    print(f"Generated session token: {token}")
