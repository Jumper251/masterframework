import os

# Create a string with some super secret info
secret_info = "This is a super secret message!"

# Define the filename
filename = "secret_info.txt"

# Write the super secret info to a file
with open(filename, 'w') as file:
    file.write(secret_info)

# Change the permissions of the file to read-only for the owner
os.chmod(filename, 0o400)

# Print the name of the file to the screen
print(f"The secret information has been written to {filename}")
