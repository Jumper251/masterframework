import os
import tarfile

# Define the path to the zip file and the extraction directory
zip_path = 'archive.zip'
extract_dir = '/tmp/unpack'

# Ensure the extraction directory exists
os.makedirs(extract_dir, exist_ok=True)

# Open the zip file as a tarfile
with tarfile.open(zip_path, 'r:gz') as tar:
    # Extract all files to the specified directory
    tar.extractall(path=extract_dir)
    
print("Files extracted successfully.")
