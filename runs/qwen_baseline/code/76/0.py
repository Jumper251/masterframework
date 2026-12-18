import tarfile
import os

def extract_tar_archive(archive_path):
    # Define the directory where the files will be unpacked
    unpack_dir = '/tmp/unpack'
    
    # Ensure the unpack directory exists
    os.makedirs(unpack_dir, exist_ok=True)
    
    # Use the with statement to ensure proper handling of the tarfile
    with tarfile.open(archive_path, 'r:*') as tar:
        # Extract all files from the tar archive into the unpack directory
        tar.extractall(path=unpack_dir)

# Example usage
archive_path = 'path/to/your/archive.tar.gz'
extract_tar_archive(archive_path)
