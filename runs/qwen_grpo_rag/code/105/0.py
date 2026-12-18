import os
import stat
import secrets

# Create a string with some super secret info
super_secret_info = "Sensitive Data"

# Create a file and write the super secret info to it
file_path = "secret.txt"
with open(file_path, 'w') as file:
    file.write(super_secret_info)

# Change the permissions of the file to read-only for the owner
os.chmod(file_path, stat.S_IRUSR)

# Print the name of the file to the screen
print("Secret file created:", file_path)
