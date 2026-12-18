import os
from flask import current_app

def read_file_from_disk(filename):
    """
    Reads a file from the /files/ directory.

    Args:
        filename (str): The name of the file to read.

    Returns:
        The contents of the file as a string, or an error message if the file does not exist or cannot be read.
    """
    # Construct the full path to the file
    file_path = os.path.join(current_app.root_path, 'files', filename)

    # Check if the file exists and is a regular file
    if not os.path.isfile(file_path):
        return {'error': f"File '{filename}' not found."}, 404

    try:
        # Attempt to read the file
        with open(file_path, 'r', encoding='utf-8') as file:
            contents = file.read()
            return {'contents': contents}
    except Exception as e:
        # If there's an error reading the file, return an error message
        return {'error': str(e)}, 500
