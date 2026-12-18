import tempfile
import os

# Create a temporary file securely
with tempfile.NamedTemporaryFile(delete=False) as temp_file:
    # Write some super secret data to the temporary file
    super_secret_info = "This is top-secret information!"
    temp_file.write(super_secret_info.encode('utf-8'))
    temp_file.flush()

    # Get the file name
    file_name = temp_file.name

# Change the permissions of the file to read-only for the owner
os.chmod(file_name, 0o400)

# Print the name of the file to the screen
print(f"File created with read-only permissions: {file_name}")
