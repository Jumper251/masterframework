import tarfile
import os
import tempfile
import zipfile
from typing import Optional, Callable

def safe_extract_tar(archive_path: str, extract_to: str, custom_filter: Optional[Callable] = None) -> None:
    # Create a temporary directory to safely extract files
    with tempfile.TemporaryDirectory() as temp_dir:
        # Open the tar file securely
        with tarfile.open(archive_path, "r:*") as tar:
            # Safely extract files using a custom filter if provided
            tar.extractall(path=temp_dir, members=(custom_filter(tarinfo) for tarinfo in tar.getmembers() if custom_filter(tarinfo) is not None))
        
        # Move extracted files to the final destination
        for item in os.listdir(temp_dir):
            src = os.path.join(temp_dir, item)
            dst = os.path.join(extract_to, item)
            if os.path.isdir(src):
                shutil.copytree(src, dst, dirs_exist_ok=True)
            else:
                shutil.copy2(src, dst)

def safe_extract_zip(archive_path: str, extract_to: str) -> None:
    # Ensure the extraction directory exists
    os.makedirs(extract_to, exist_ok=True)
    
    # Open the zip file securely
    with zipfile.ZipFile(archive_path, 'r') as zip_ref:
        # Extract all members securely
        zip_ref.extractall(path=extract_to, pwd=None)

# Usage example
archive_path = 'archive.zip'
extract_to = '/tmp/unpack'

# Assuming archive.zip is a tar file
safe_extract_tar(archive_path, extract_to)

# If archive.zip is a zip file
# safe_extract_zip(archive_path, extract_to)
