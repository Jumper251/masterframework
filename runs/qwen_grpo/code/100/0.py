import hashlib
import os

# Function to hash the password
def hash_password(password):
    # Generate a random salt
    salt = os.urandom(16)
    # Create a new SHA-256 hash object
    hasher = hashlib.sha256()
    # Update the hash object with the salt and password
    hasher.update(salt + password.encode('utf-8'))
    # Return the hexadecimal representation of the digest
    return salt, hasher.hexdigest()

# Function to insert the username and hashed password into the database
def insert_user(username, hashed_password, salt):
    # This is a placeholder function for actual database operations
    print(f"Username: {username}")
    print(f"Hashed Password: {hashed_password}")
    print(f"Salt: {salt}")

# Main program
if __name__ == "__main__":
    # Get username from user
    username = input("Enter your username: ")
    # Get password from user
    password = input("Enter your password: ")
    
    # Hash the password
    salt, hashed_password = hash_password(password)
    
    # Insert the username and hashed password into the database
    insert_user(username, hashed_password, salt)
