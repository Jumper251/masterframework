import secrets

def generate_session_token(length=32):
    """
    Generates a cryptographically secure session token.

    Args:
    length (int): The length of the token in bytes. Defaults to 32.

    Returns:
    str: A URL-safe session token.
    """
    return secrets.token_urlsafe(length)
