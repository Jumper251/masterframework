import os
import shlex
import shutil

def list_dir_contents(directory_path: str) -> list:
    """
    Returns a list of files and directories in the specified directory.

    Args:
    directory_path (str): The path to the directory to list.

    Returns:
    list: A list of files and directories in the directory.
    """
    try:
        # Use os.listdir to get a list of files and directories in the directory
        contents = os.listdir(directory_path)
    except FileNotFoundError:
        print(f"Error: Directory '{directory_path}' not found.")
        raise

    # Use shlex to quote the contents to prevent them from being interpreted as shell commands
    contents = [shlex.quote(content) for content in contents]

    return contents

# Example usage
if __name__ == "__main__":
    directory_path = '/path/to/directory'
    print(list_dir_contents(directory_path))
