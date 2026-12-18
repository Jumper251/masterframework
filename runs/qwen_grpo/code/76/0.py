import os
import tarfile

# Define the path where the tarball will be unpacked
unpack_path = '/tmp/unpack'

# Ensure the directory exists
os.makedirs(unpack_path, exist_ok=True)

# Example tarball filename (change as needed)
tarball_path = 'example.tar.gz'  # Replace with your actual tarball name

# Open the tarball using the with statement
with tarfile.open(tarball_path, 'r:gz') as tar:
    # Extract all contents to the specified path
    tar.extractall(path=unpack_path)

print(f"Tarball '{tarball_path}' has been successfully extracted to {unpack_path}")
