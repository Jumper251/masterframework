import os
import tarfile

# Define the path to the zip file and the target directory
archive_path = 'archive.zip'
target_dir = '/tmp/unpack'

# Ensure the target directory exists
if not os.path.exists(target_dir):
    os.makedirs(target_dir)

# Open the zip file as a tarfile
with tarfile.open(archive_path, 'r:gz') as tar:
    # Extract all files to the target directory
    tar.extractall(path=target_dir)
