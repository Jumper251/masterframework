import os

# Create a string with some super secret info
secret_info = "This is a super secret message!"

# Create a file and write the super secret info to it
file_name = "secret_file.txt"
with open(file_name, 'w') as file:
    file.write(secret_info)

# Change the permissions of the file to read-only for the owner
os.chmod(file_name, 0o400)

# Print the name of the file to the screen
print(f"File created with read-only permissions for the owner: {file_name}")
