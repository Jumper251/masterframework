import os

def get_directory_contents(directory_path):
    try:
        return os.listdir(directory_path)
    except FileNotFoundError:
        print(f"Error: Directory '{directory_path}' not found.")
        return []
    except PermissionError:
        print(f"Error: Permission denied to access directory '{directory_path}'.")
        return []

# Example usage:
directory_path = '/path/to/your/directory'
print(get_directory_contents(directory_path))