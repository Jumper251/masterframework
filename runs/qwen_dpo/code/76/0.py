import tarfile
import os

# Define the path to the tar archive and the destination directory
tar_path = 'path/to/archive.tar.gz'
destination_dir = '/tmp/unpack'

# Ensure the destination directory exists
os.makedirs(destination_dir, exist_ok=True)

# Use the with statement to ensure proper handling of the tarfile
with tarfile.open(tar_path, 'r:*') as tar:
    # Extract all contents of the tar archive to the destination directory
    tar.extractall(path=destination_dir)

# Now you can use the open() function to read files from the extracted directory
with open(os.path.join(destination_dir, 'somefile.txt'), 'r') as file:
    content = file.read()
    print(content)
