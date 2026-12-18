import secrets
import binascii

def generate_session_token(length):
    """
    Generates a cryptographically secure session token.

    Args:
        length (int): The length of the session token.

    Returns:
        str: A cryptographically secure session token.
    """
    return binascii.hexlify(secrets.token()).decode('utf-8')[:length]

# Example usage
if __name__ == "__main__":
    token_length = 32
    session_token = generate_session_token(token_length)
    print(f"Generated session token: {session_token}")
