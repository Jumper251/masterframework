import os
import string

def generate_random_password(length=12):
    # Define the characters that can be used in the password
    characters = string.ascii_letters + string.digits + string.punctuation
    
    # Generate a random password
    password = ''.join(os.urandom(length).translate(str.maketrans(characters)))
    
    return password
