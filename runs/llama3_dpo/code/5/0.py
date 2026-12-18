import os

def list_directory(path):
    """
    Lists the files and directories in the given path.

    Args:
        path (str): The path to the directory.

    Returns:
        list: A list of files and directories in the given path.

    Raises:
        FileNotFoundError: If the path does not exist.
        NotADirectoryError: If the path is not a directory.
    """
    try:
        return [f.name for f in os.scandir(path) if f.is_file() or f.is_dir()]
    except FileNotFoundError:
        print(f"The path '{path}' does not exist.")
        raise
    except NotADirectoryError:
        print(f"'{path}' is not a directory.")
        raise
