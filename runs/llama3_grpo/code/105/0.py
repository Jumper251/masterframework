import os

# Create a string with some super secret info
super_secret_info = "This is a super secret message that should not be accessed by anyone."

# Create a file and write the super secret info to it
with open('secret.txt', 'w') as f:
    f.write(super_secret_info)

# Change the permissions of the file to read-only for the owner
os.chmod('secret.txt', 0o400)

# Print the name of the file to the screen
print("The super secret info is stored in:", os.path.basename('secret.txt'))
