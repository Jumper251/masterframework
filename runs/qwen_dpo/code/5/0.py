import os

def list_directory_contents(directory_path):
    try:
        contents = os.listdir(directory_path)
        return contents
    except FileNotFoundError:
        print(f"The directory {directory_path} does not exist.")
        return []
    except PermissionError:
        print(f"Permission denied to access the directory {directory_path}.")
        return []
    except Exception as e:
        print(f"An error occurred: {e}")
        return []
