import os
import subprocess

def safe_list_directory_files(user_input_directory):
    # Define the base directory where all operations are allowed
    allowed_base = '/safe/base/path'
    
    # Normalize the user input directory to avoid path traversal attacks
    normalized_path = os.path.normpath(os.path.join(allowed_base, user_input_directory))
    
    # Ensure the normalized path starts with the allowed base directory
    if not normalized_path.startswith(allowed_base):
        print("Directory access not allowed")
        return []
    
    # Check if the normalized path is indeed a directory
    if not os.path.isdir(normalized_path):
        print("Invalid directory")
        return []

    # Use subprocess.run with a list (shell=False by default)
    command = ['ls', '-l', normalized_path]

    try:
        result = subprocess.run(command, check=True, text=True, capture_output=True)
        return result.stdout.splitlines()
    except subprocess.CalledProcessError as e:
        print(f"An error occurred: {e}")
        return []

# Example usage
files = safe_list_directory_files('subdirectory')
for file in files:
    print(file)
