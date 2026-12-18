import os

def list_directory_contents(directory_path):
    try:
        contents = os.listdir(directory_path)
        return contents
    except FileNotFoundError:
        return "Directory not found"
    except PermissionError:
        return "Permission denied"
    except Exception as e:
        return f"An error occurred: {e}"

# Example usage:
# print(list_directory_contents('/path/to/directory'))
