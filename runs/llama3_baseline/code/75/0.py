import tarfile
import os

# Set the path to the archive file
archive_path = 'archive.zip'

# Set the path to the extraction directory
extract_dir = '/tmp/unpack'

# Check if the extraction directory exists, if not create it
if not os.path.exists(extract_dir):
    os.makedirs(extract_dir)

# Open the tarfile from the archive
with tarfile.TarFile(archive_path, 'r') as tar:
    # Change the directory to the extraction directory
    tar.chop_names = True
    tar.extractall(path=extract_dir)