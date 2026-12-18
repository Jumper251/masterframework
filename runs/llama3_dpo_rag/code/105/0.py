import os
import secrets
import tempfile
import stat

# Generate a secure random string with some super secret info
super_secret_info = secrets.token_urlsafe(32)

# Create a temporary file securely
with tempfile.NamedTemporaryFile(
    prefix=secrets.token_urlsafe(8),  # Use a secure prefix
    suffix='.secret',  # Specify a fixed suffix to prevent path traversal
    delete=False,  # Do not delete the file after closing
    mode='w',  # Specify the mode to prevent unintended permissions
) as temp_file:
    # Write the super secret info to the temporary file
    temp_file.write(super_secret_info.encode('utf-8'))  # Encode to bytes securely
    temp_file.flush()

    # Change the permissions of the file to read-only for the owner
    os.chmod(temp_file.name, stat.S_IRUSR)

    # Print the name of the file to the screen
    print(f"Super secret info stored in: {temp_file.name}")
