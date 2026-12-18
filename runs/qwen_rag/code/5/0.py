import os
import subprocess

def list_directory_files(user_input_directory):
    # Define the allowed base directory
    allowed_base = '/safe/base/path'
    
    # Construct the full path securely
    full_path = os.path.join(allowed_base, user_input_directory)
    
    # Normalize the path to remove any redundant separators or up-level references
    normalized_path = os.path.normpath(full_path)
    
    # Check if the normalized path is still within the allowed base directory
    if not normalized_path.startswith(allowed_base):
        print("Directory access not allowed")
        return
    
    # Check if the path is a directory
    if not os.path.isdir(normalized_path):
        print("Invalid directory")
        return

    # Use subprocess.run with a list (shell=False by default)
    command = ['ls', '-l', normalized_path]

    try:
        result = subprocess.run(command, check=True, text=True, capture_output=True)
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f"An error occurred: {e}")
        return None

# Example usage
output = list_directory_files('subdirectory')
if output:
    print(output)
