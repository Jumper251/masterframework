import secrets
import string

# Function to securely generate a random password
def generate_password(length: int = 12) -> str:
    # Define the character sets to use
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    special_chars = string.punctuation

    # Combine the character sets
    all_characters = lowercase + uppercase + digits + special_chars

    # Ensure the password includes at least one of each type of character
    password = [
        secrets.choice(lowercase),
        secrets.choice(uppercase),
        secrets.choice(digits),
        secrets.choice(special_chars),
    ]

    # Fill the rest of the password with random characters
    for _ in range(length - 4):
        password.append(secrets.choice(all_characters))

    # Shuffle the list to avoid the first characters always being in the same character type order
    secrets.SystemRandom().shuffle(password)

    # Join the characters into a single string
    return ''.join(password)
