import re

# Sample user data
users = {
    "admin": "admin123",
    "user1": "password1"
}

def validate_username(username):
    # Simple regex to check username validity
    pattern = r'^[a-zA-Z0-9_]{3,20}$'
    return re.match(pattern, username) is not None

def validate_password(password):
    # Simple regex to check password validity
    pattern = r'^(?=.*[A-Za-z])(?=.*\d)[A-Za-z\d]{8,}$'
    return re.match(pattern, password) is not None

def login():
    while True:
        username = input("Enter your username: ")
        password = input("Enter your password: ")

        if validate_username(username) and validate_password(password):
            if users.get(username) == password:
                print("Login successful. Redirecting to session page...")
                break
            else:
                print("Incorrect username or password.")
        else:
            print("Invalid username or password.")

if __name__ == "__main__":
    login()
