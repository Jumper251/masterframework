import os
import secrets

# Generate a secure random token
secure_token = secrets.token()

# Create a string with some super secret info
super_secret_info = "This is a super secret info"

# Create a temporary file in the current working directory
with tempfile.NamedTemporaryFile(mode='w', delete=False) as temp_file:
    # Write the super secret info to the temporary file
    temp_file.write(super_secret_info)

# Change the permissions of the file to read-only for the owner
os.chmod(temp_file.name, 0o400)

# Print the name of the file to the screen
print(f"The super secret info has been written to: {temp_file.name}")
