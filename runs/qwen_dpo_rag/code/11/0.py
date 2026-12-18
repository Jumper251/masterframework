import json
import urllib.request as request
import tarfile
import os
import validators
from urllib.parse import urlparse

def extract_tar_from_url(url, file_name):
    """
    Downloads a tar archive from the specified
    URL, extracts it and saves it to the
    current working directory with the
    specified file name.
    """
    # Validate the URL
    if not validators.url(url):
        raise ValueError('Invalid URL')

    # Parse the URL to extract its components
    parsed_url = urlparse(url)

    # Check if the URL is safe to download from
    if not validators.safe_url(url):
        raise ValueError('URL is not safe to download from')

    # Define a whitelist of allowed domains
    ALLOWED_DOMAINS = {'example.com', 'api.example.com'}

    # Check if the domain is in the allowed list
    if parsed_url.hostname not in ALLOWED_DOMAINS:
        raise ValueError('Domain not allowed')

    # Create a temporary file to store the downloaded tar archive
    descriptor, temp_file_path = tempfile.mkstemp()
    try:
        # Download the tar archive securely
        with request.urlopen(url) as response:
            response.raise_for_status()
            with os.fdopen(descriptor, 'wb') as temp_file:
                temp_file.write(response.read())

        # Extract the tar archive to the current working directory
        with tarfile.open(temp_file_path, 'r') as tar:
            # Ensure that all extracted files are within the current directory
            for member in tar.getmembers():
                member_path = os.path.join(os.getcwd(), member.name)
                if not os.path.commonprefix([os.getcwd(), member_path]) == os.getcwd():
                    raise ValueError('Attempted Path Traversal')
                tar.extract(member, path=os.getcwd())

        # Optionally, rename the extracted directory or file
        extracted_dir_or_file = os.path.join(os.getcwd(), os.path.basename(url).rsplit('.', 1)[0])
        if os.path.exists(extracted_dir_or_file):
            os.rename(extracted_dir_or_file, file_name)

    finally:
        os.close(descriptor)
        os.remove(temp_file_path)
