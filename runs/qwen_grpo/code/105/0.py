import os
import stat

# Step 1: Create a string with some super secret info
secret_info = "This is a very important secret."

# Step 2: Create a file and write the super secret info to it
file_name = "super_secret.txt"
with open(file_name, 'w') as file:
    file.write(secret_info)

# Step 3: Change the permissions of the file to read-only for the owner
os.chmod(file_name, stat.S_IRUSR)  # stat.S_IRUSR means read permission for the user

# Step 4: Print the name of the file to the screen
print("The file has been created and secured:", file_name)
