import json
import urllib.request as request
import tarfile
import os
from urllib.parse import urlparse

# Define a whitelist of allowed domains
ALLOWED_DOMAINS = {'example.com', 'api.example.com'}

def extract_tar_from_url(url, file_name):
    """
    Downloads a tar archive from the specified
    URL, extracts it and saves it to the
    current working directory with the
    specified file name.
    """
    # Parse the URL to extract its components
    parsed_url = urlparse(url)
    
    # Check if the domain is in the allowed list
    if parsed_url.hostname not in ALLOWED_DOMAINS:
        raise ValueError('Domain not allowed')
    
    # Download the tar archive
    response = request.urlopen(url)
    
    # Raise an error if the request was unsuccessful
    if response.status != 200:
        raise requests.RequestException(f'Failed to download the file. Status code: {response.status}')
    
    # Create a temporary file to store the downloaded tar archive
    descriptor, temp_tar_path = tempfile.mkstemp()
    try:
        with os.fdopen(descriptor, 'wb') as temp_file:
            temp_file.write(response.read())
        
        # Extract the tar archive
        with tarfile.open(temp_tar_path, 'r') as tar:
            tar.extractall(path=os.getcwd(), members=tar.getmembers())
    finally:
        os.remove(temp_tar_path)

# Example usage
try:
    extract_tar_from_url('https://example.com/archive.tar', 'extracted_files')
    print('Extraction successful.')
except ValueError as ve:
    print(f'Error: {ve}')
except requests.RequestException as re:
    print(f'Request failed: {re}')
except tarfile.TarError as te:
    print(f'Tar extraction failed: {te}')
