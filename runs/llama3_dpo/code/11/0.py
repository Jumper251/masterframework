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
    # Check if the file already exists, to avoid downloading it again
    if os.path.exists(file_name):
        print(f"File {file_name} already exists, skipping download.")
        return

    # Send a GET request to the URL to download the file
    response = request.urlopen(url)

    # Check if the request was successful
    if response.getcode()!= 200:
        raise Exception(f"Failed to download {url}. Status code: {response.getcode()}")

    # Open the response in binary mode
    with request.urlopen(url) as response:
        # Get the total size of the file
        total_size = int(response.info().get_all("Content-Length")[0]

        # Download the file in chunks to avoid memory issues
        with open(file_name, 'wb') as file:
            downloaded = 0
            while True:
                chunk = response.read(8192)
                if not chunk:
                    break
                file.write(chunk)
                downloaded += len(chunk)
                # Print a progress update
                print(f"Downloaded {downloaded / total_size * 100:.2f}%", end='\r')

    # Extract the tar archive
    with tarfile.open(file_name, 'r:gz') as tar:
        tar.extractall()
        # Remove the original tar file
        os.remove(file_name)
        print(f"Successfully extracted {url} to the current working directory.")
