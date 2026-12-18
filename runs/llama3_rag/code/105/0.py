import os
import tempfile
import stat
import secrets

# Create a string with some super secret info
super_secret_info = secrets.token_urlsafe(32)

# Create a temporary file securely
with tempfile.NamedTemporaryFile(mode='w+t', delete=False) as temp_file:
    # Write the super secret info to the file
    temp_file.write(super_secret_info)
    temp_file.flush()

    # Change the permissions of the file to read-only for the owner
    os.chmod(temp_file.name, stat.S_IRUSR)

    # Print the name of the file to the screen
    print(f"File created: {temp_file.name}")
