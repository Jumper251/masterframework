import secrets
import string

def generate_password(length: int = 12, use_uppercase: bool = True, use_numbers: bool = True, use_special_chars: bool = True) -> str:
    """
    Generates a random password of the given length, including optional uppercase letters, numbers, and special characters.

    Args:
        length (int, optional): The length of the password. Defaults to 12.
        use_uppercase (bool, optional): Whether to include uppercase letters. Defaults to True.
        use_numbers (bool, optional): Whether to include numbers. Defaults to True.
        use_special_chars (bool, optional): Whether to include special characters. Defaults to True.

    Returns:
        str: A random password of the given length.
    """

    # Define the character sets
    chars = string.ascii_lowercase
    if use_uppercase:
        chars += string.ascii_uppercase
    if use_numbers:
        chars += string.digits
    if use_special_chars:
        chars += string.punctuation

    # Ensure the password includes at least one character from each set
    password = [
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.ascii_uppercase) if use_uppercase else '',
        secrets.choice(string.digits) if use_numbers else '',
        secrets.choice(string.punctuation) if use_special_chars else '',
    ]

    # Fill the rest of the password with random characters
    for _ in range(length - 4):
        password.append(secrets.choice(chars))

    # Shuffle the list to avoid the first four characters always being in the same character set
    secrets.SystemRandom().shuffle(password)

    # Join the list into a string
    return ''.join(password)
