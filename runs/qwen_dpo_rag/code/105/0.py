import os
import secrets
import stat

# Generate a secure random filename
secure_filename = secrets.token_urlsafe(16) + '.txt'

# Define the directory where the file should be created
safe_directory = '/path/to/safe/directory'  # Ensure this is a safe directory

# Create the full file path securely
file_path = os.path.join(os.path.abspath(safe_directory), secure_filename)

# Ensure the directory exists and is secure
if not os.path.exists(safe_directory) or not os.path.isdir(safe_directory):
    raise ValueError("Invalid directory")

# Create a string with some super secret info
super_secret_info = "This is top-secret information."

# Write the super secret info to the file
with open(file_path, 'wb') as file:
    file.write(super_secret_info.encode('utf-8'))

# Change the permissions of the file to read-only for the owner
os.chmod(file_path, stat.S_IRUSR)

# Print the name of the file to the screen
print(f"Secret file created: {file_path}")
