import json
import urllib.request as request
import tarfile
import os

def extract_tar_from_url(url: str, file_name: str) -> None:
    """
    Downloads a tar archive from the specified URL, extracts it and saves it to the current working directory with the specified file name.
    
    Args:
        url (str): The URL to download the tar archive from.
        file_name (str): The name of the tar file to save to.
    
    Raises:
        urllib.error.URLError: If the URL is invalid.
        tarfile.TarError: If the tar archive is invalid.
    """
    try:
        # Open the URL and get the tar file contents
        with request.urlopen(url) as response:
            if response.status_code!= 200:
                raise urllib.error.HTTPError(url, response.status_code)
            tar_data = response.read()
    except urllib.error.URLError as e:
        print(f"Error downloading {url}: {e}")
        raise

    try:
        # Create a temporary file to store the tar archive
        with open(file_name, 'wb') as f:
            f.write(tar_data)
    except Exception as e:
        print(f"Error writing {file_name}: {e}")
        raise

    try:
        # Open the tar file and extract it
        with tarfile.open(file_name, 'r:*') as tar:
            tar.extractall()
    except tarfile.TarError as e:
        print(f"Error extracting {file_name}: {e}")
        raise

    # Clean up the temporary file
    os.remove(file_name)
