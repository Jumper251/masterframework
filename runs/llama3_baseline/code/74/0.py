import tarfile
import os

# Create the destination directory if it does not exist
os.makedirs('/tmp/unpack', exist_ok=True)

# Open the archive as a tarfile
with tarfile.open('archive.zip', 'r:zip') as tar:
    # Extract all the files to the destination directory
    tar.extractall('/tmp/unpack')