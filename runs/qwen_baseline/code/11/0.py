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
    # Download the tar file from the URL
    response = request.urlopen(url)
    with open(file_name, 'wb') as f:
        f.write(response.read())

    # Extract the tar file
    with tarfile.open(file_name, 'r') as tar:
        tar.extractall()

    # Remove the downloaded tar file
    os.remove(file_name)

# Example usage:
# extract_tar_from_url('http://example.com/archive.tar.gz', 'archive.tar.gz')
