import tarfile
import os

# Define the path to the archive and the target directory
archive_path = 'archive.zip'
target_directory = '/tmp/unpack'

# Ensure the target directory exists
os.makedirs(target_directory, exist_ok=True)

# Open the archive as a tarfile
with tarfile.open(archive_path, 'r:zip') as tar:
    # Extract all files to the target directory
    tar.extractall(path=target_directory)
