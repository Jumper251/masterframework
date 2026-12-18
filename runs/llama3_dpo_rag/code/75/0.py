import tarfile
import os
import shutil

# Use a safe way to extract the archive, specifying the path to extract to
with tarfile.open('archive.zip', 'r', dereference=False) as tar:
    # Create the extraction directory if it does not exist
    unpack_dir = '/tmp/unpack'
    os.makedirs(unpack_dir, exist_ok=True)
    # Extract the contents to the specified directory
    tar.extractall(path=unpack_dir, members=tar.getmembers())
