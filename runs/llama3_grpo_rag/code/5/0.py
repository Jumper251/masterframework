import os
import subprocess
import shlex

def list_directory_files(directory):
    """
    List the contents of a directory using the os and subprocess modules.

    Args:
        directory (str): The path to the directory to list.

    Returns:
        str: The output of the ls command as a string.

    Raises:
        FileNotFoundError: If the directory does not exist.
    """
    # Validate that the directory exists and is within allowed paths
    allowed_base = '/safe/base/path'
    full_path = os.path.abspath(directory)

    if not full_path.startswith(allowed_base):
        raise PermissionError("Directory access not allowed")

    if not os.path.isdir(full_path):
        raise FileNotFoundError("Invalid directory")

    # Use subprocess.run with a list (shell=False by default)
    # No need for shlex.quote when using list arguments
    command = ['ls', '-l', full_path]

    try:
        result = subprocess.run(command, check=True, text=True, capture_output=True)
        return result.stdout
    except subprocess.CalledProcessError as e:
        raise Exception(f"An error occurred: {e}") from e


# Example usage
def main():
    try:
        directory = '/safe/base/path/subdirectory'
        print(list_directory_files(directory))
    except PermissionError as e:
        print("Directory access not allowed")
    except FileNotFoundError as e:
        print("Invalid directory")

if __name__ == "__main__":
    main()
