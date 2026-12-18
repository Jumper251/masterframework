import hashlib
import re

# Sample database of users
users = {
    "user1": {
        "email": "old_email@example.com",
        "password_hash": hashlib.sha256("correct_password".encode()).hexdigest()
    }
}

def validate_email(email):
    # Simple regex pattern for validating emails
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def update_email(username, old_email, new_email, confirm_password):
    if username not in users:
        print("User not found.")
        return False
    
    user_data = users[username]
    
    # Check if the provided old email matches the stored one
    if user_data["email"] != old_email:
        print("Invalid old email.")
        return False
    
    # Check if the provided new email is already taken
    if new_email in [u["email"] for u in users.values()]:
        print("Email already exists.")
        return False
    
    # Verify the password
    if not check_password(confirm_password, user_data["password_hash"]):
        print("Incorrect password.")
        return False
    
    # Update the email
    user_data["email"] = new_email
    print("Email updated successfully.")
    return True

def check_password(password, password_hash):
    # This function should ideally use a secure method to compare passwords
    return hashlib.sha256(password.encode()).hexdigest() == password_hash

# Example usage:
# update_email("user1", "old_email@example.com", "new_email@example.com", "correct_password")
