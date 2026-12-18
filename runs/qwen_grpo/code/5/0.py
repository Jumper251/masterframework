import os

def list_directory_contents(directory_path):
    try:
        # List all files and directories in the given path
        contents = os.listdir(directory_path)
        return contents
    except FileNotFoundError:
        print("Directory not found.")
        return None
