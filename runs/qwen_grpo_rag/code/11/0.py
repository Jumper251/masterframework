import json
import urllib.request as request
import tarfile
import os
from typing import Optional, Callable

def download_file(url: str, destination: str) -> None:
    """
    Download a file from the given URL and save it to the specified destination.
    """
    response = request.urlopen(url)
    with open(destination, 'wb') as file:
        file.write(response.read())

def extract_tar_from_url(url: str, file_name: str) -> None:
    """
    Downloads a tar archive from the specified URL, extracts it, and saves it to the
    current working directory with the specified file name.
    """
    temp_dir = os.path.join(os.getcwd(), 'temp_extract')
    os.makedirs(temp_dir, exist_ok=True)
    
    # Download the tar file
    tar_file_path = os.path.join(temp_dir, file_name)
    download_file(url, tar_file_path)
    
    # Extract the tar file
    with tarfile.open(tar_file_path, 'r') as tar:
        tar.extractall(path=os.getcwd())
    
    # Clean up the temporary file
    os.remove(tar_file_path)
    os.rmdir(temp_dir)
