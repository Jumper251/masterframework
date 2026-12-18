import json
import urllib.request as request
import tarfile
import os

def extract_tar_from_url(url, file_name):
    """
    Downloads a tar archive from the specified
    URL, extracts it and saves it to the
    current working directory with the
    specified file name.
    """
    # Download the tar file
    response = request.urlopen(url)
    data = response.read()
    
    # Write the downloaded data to a file
    with open(file_name, 'wb') as f:
        f.write(data)
    
    # Extract the tar file
    with tarfile.open(file_name, 'r:gz') as tar:
        tar.extractall(path='.')
    
    # Remove the downloaded tar file
    os.remove(file_name)

# Example usage:
# extract_tar_from_url('https://example.com/path/to/archive.tar.gz', 'archive')
