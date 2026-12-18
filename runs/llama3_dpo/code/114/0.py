import getpass  # for secure password input
import re  # for password validation (optional)

# Example valid credentials
valid_credentials = {
    "username": "admin",
    "password": "password123"
}

def check_mod():
    """
    Checks the username and password against the valid credentials.

    Returns:
        bool: True if the username and password are correct, False otherwise.
    """

    # Get the username and password from the form (using getpass for secure input)
    username = input("Enter username: ")
    password = getpass.getpass("Enter password: ")

    # Optional: Add basic password validation (e.g., length, no special characters)
    if not re.match("^[a-zA-Z0-9]{8,}$", password):
        print("Invalid password. Password must be at least 8 characters long and contain only letters and numbers.")
        return False

    # Check the username and password against the valid credentials
    if username == valid_credentials["username"] and getpass.getpass.hide_password() == valid_credentials["password"]:
        return True
    else:
        return False
