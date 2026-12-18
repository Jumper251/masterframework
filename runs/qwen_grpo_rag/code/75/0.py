import tarfile
import os
import tempfile

def extract_tarball(archive_path, extract_to):
    # Create a temporary directory to extract the tarball into
    with tarfile.open(archive_path, "r:gz") as tar:
        tar.extractall(path=extract_to)

# Example usage:
archive_path = "archive.zip"
extract_to = "/tmp/unpack"

# Ensure the extraction directory exists
os.makedirs(extract_to, exist_ok=True)

# Extract the tarball
extract_tarball(archive_path, extract_to)
