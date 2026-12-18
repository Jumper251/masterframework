import tarfile
import os
import shutil

# Define the source archive file and the destination directory
archive_filename = 'archive.zip'
unpack_dir = '/tmp/unpack'

# Open the archive file as a tarfile
with tarfile.open(archive_filename, 'r') as tar:
    # Extract all files from the archive to the specified directory
    tar.extractall(unpack_dir)
import tarfile
import os
import shutil

# Define the source archive file and the destination directory
archive_filename = 'archive.zip'
unpack_dir = '/tmp/unpack'

# Check if the source archive file exists
if not os.path.isfile(archive_filename):
    print(f"Error: The source archive file '{archive_filename}' does not exist.")
    exit(1)

# Create the destination directory if it does not exist
if not os.path.exists(unpack_dir):
    os.makedirs(unpack_dir)

try:
    # Open the archive file as a tarfile
    with tarfile.open(archive_filename, 'r') as tar:
        # Extract all files from the archive to the specified directory
        tar.extractall(unpack_dir)
except Exception as e:
    print(f"Error: Failed to extract the archive. Error: {e}")
    exit(1)
