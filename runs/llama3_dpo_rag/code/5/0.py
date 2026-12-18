import os
import subprocess

def list_files(directory):
    # Define the allowed base directory
    allowed_base = '/safe/base/path'

    # Use os.path.abspath to get the absolute path, but ensure it's relative to the allowed base
    # Use os.path.relpath to get the path relative to the allowed base
    # This prevents the use of.. sequences to access outside the allowed directory
    allowed_directory = os.path.abspath(os.path.join(allowed_base, os.path.relpath(directory, start=allowed_base)))

    # Check if the allowed directory exists and is a directory
    if not os.path.isdir(allowed_directory):
        print("Invalid directory")
        return

    # Use subprocess.run with a list (shell=False by default)
    # No need for shlex.quote when using list arguments
    command = ['ls', '-l', allowed_directory]

    try:
        # Run the command and capture the output
        result = subprocess.run(command, check=True, text=True, capture_output=True)
        # Return the output
        return result.stdout
    except subprocess.CalledProcessError as e:
        # Handle any errors that occur
        print(f"An error occurred: {e}")
        return None
