import os
import tempfile
from typing import Optional
from pathlib import Path
import shutil
from werkzeug.utils import secure_filename
from flask import current_app

def upload_file(file: Optional[object], content_disposition: dict) -> tuple[str, str]:
    """
    Handles file upload and saves it to the uploads directory.

    Args:
    - file: The file object to be uploaded.
    - content_disposition: The Content-Disposition header.

    Returns:
    - A tuple containing the file path and the filename.
    """

    # Get the filename from the Content-Disposition header, ensuring it's safe
    filename = secure_filename(content_disposition['filename'].split('=')[-1])

    # Ensure the uploads directory exists and is writable
    uploads_dir = Path(current_app.config['UPLOAD_FOLDER'])
    if not uploads_dir.is_dir():
        # Create the directory if it doesn't exist
        os.makedirs(uploads_dir, exist_ok=True, mode=0o700)
    if not os.access(uploads_dir, os.W_OK):
        # If the directory is not writable, raise an exception
        raise PermissionError("The uploads directory is not writable.")

    # Create a temporary file to store the file contents
    with tempfile.NamedTemporaryFile(mode='wb', dir=uploads_dir, delete=False) as temp_file:
        # Write the file contents to the temporary file in chunks
        for chunk in file:
            temp_file.write(chunk)
        # Get the path to the temporary file
        temp_file_path = temp_file.name

    # Move the temporary file to its final location
    try:
        # Use shutil.move to safely move the file
        shutil.move(temp_file_path, uploads_dir / filename)
    except OSError as e:
        # If the move fails, delete the temporary file
        os.unlink(temp_file_path)
        raise

    # Return the file path and the filename
    return str(uploads_dir / filename), filename
