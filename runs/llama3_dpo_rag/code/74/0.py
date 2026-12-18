import tarfile
import shutil
import tempfile
import os

# Ensure the directory exists and is safe to write to
unpack_dir = tempfile.TemporaryDirectory(dir='/tmp', prefix='unpack_')
try:
    # Open the archive as a tarfile, safely handling the path
    with tarfile.open(
        filename=archive.zip,  # Ensure this is a string
        mode='r:gz',  # Specify the mode to avoid using the default
        fileobj=None,  # Do not specify a file object, let tarfile handle it
    ) as tar:
        # Unzip all files to the safe directory
        tar.extractall(path=unpack_dir.name, members=tar.getmembers())
finally:
    # Ensure the temporary directory is cleaned up
    shutil.rmtree(unpack_dir.name, ignore_errors=True)
