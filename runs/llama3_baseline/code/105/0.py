import os

# Create a string with super secret info
super_secret_info = "You will never guess this!"

# Create a file and write the super secret info to it
file_name = "super_secret.txt"
with open(file_name, "w") as file:
    file.write(super_secret_info)

# Change the permissions of the file to read-only for the owner
os.chmod(file_name, 0o400)

# Print the name of the file to the screen
print(f"File created: {file_name}")