import subprocess
import os
import shutil

def validate_directory_path(path):
    """Validate that the directory exists and is within allowed paths"""
    allowed_base = '/safe/base/path'
    full_path = os.path.abspath(path)
    
    if not full_path.startswith(allowed_base):
        raise ValueError("Directory access not allowed")
    
    if not os.path.isdir(full_path):
        raise ValueError("Invalid directory")

def execute_ls_command(directory):
    """Securely execute the ls command in the specified directory"""
    validate_directory_path(directory)
    
    # Use subprocess.run with a list (shell=False by default)
    # No need for shlex.quote when using list arguments
    command = ['ls', '-l', directory]

    try:
        result = subprocess.run(command, check=True, text=True, capture_output=True)
        return result.stdout
    except subprocess.CalledProcessError as e:
        raise Exception(f"An error occurred: {e}")

def get_directory_files(directory):
    """Get the list of files in the specified directory"""
    return execute_ls_command(directory)

# Example usage
if __name__ == "__main__":
    directory = '/safe/base/path/subdirectory'
    try:
        files = get_directory_files(directory)
        print(files)
    except Exception as e:
        print(f"Error: {e}")
