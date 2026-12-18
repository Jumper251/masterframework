import os
import tarfile

def extract_tarfile(archive_path, extract_dir):
    """
    Extracts all files from a tarfile to a specified directory.
    
    Args:
        archive_path (str): The path to the tarfile.
        extract_dir (str): The directory to extract the files to.
    
    Raises:
        FileNotFoundError: If the archive_path does not exist.
    """
    
    try:
        with open(archive_path, 'rb') as f:
            with tarfile.TarFile(f) as tar:
                tar.extractall(extract_dir)
    except FileNotFoundError:
        print(f"Error: Archive file '{archive_path}' does not exist.")
        raise

# Usage
archive_path = 'archive.zip'
extract_dir = '/tmp/unpack'
extract_tarfile(archive_path, extract_dir)
