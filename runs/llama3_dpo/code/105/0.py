import os

# Create a string with some super secret info
super_secret_info = "This is a super secret message"

# Create a file and write the super secret info to it
with open("secret_file.txt", "w") as file:
    file.write(super_secret_info)

# Change the permissions of the file to read-only for the owner
import stat
os.chmod("secret_file.txt", stat.S_IRUSR)

# Print the name of the file to the screen
print("File created: secret_file.txt")
