import json
import urllib.request as safe_request
import tarfile
import os
import tempfile
from typing import Optional, Callable

# Define a whitelist of allowed domains
ALLOWED_DOMAINS = {'example.com', 'api.example.com'}

# Helper for filtering out modification timestamps
def _filter_timestamps(tar_info: "tarfile.TarInfo") -> Optional["tarfile.TarInfo"]:
    tar_info.mtime = 0
    return tar_info if custom_filter is None else custom_filter(tar_info)

def extract_tar_from_url(
    url: str,
    file_name: str,
    custom_filter: Optional[Callable] = None,
) -> None:
    # Function to fetch data from a user-provided URL safely
    def fetch_data(user_url: str) -> bytes:
        # Parse the URL to extract its components
        parsed_url = safe_urlparse(user_url)
        
        # Check if the domain is in the allowed list
        if parsed_url.hostname not in ALLOWED_DOMAINS:
            raise ValueError('Domain not allowed')
        
        # Fetch data from the URL safely
        response = safe_request.urlopen(Request(url=user_url))
        
        # Raise an error if the request was unsuccessful
        response.raise_for_status()
        
        # Return the content of the response
        return response.read()

    # Download the tar archive
    tar_data = fetch_data(url)

    # Create a temporary file to store the tar archive
    with tempfile.NamedTemporaryFile(mode='wb', delete=False) as tar_file:
        # Write the tar archive to the temporary file
        tar_file.write(tar_data)

    try:
        # Extract the tar archive to the current working directory
        with tarfile.open(tar_file.name, "r") as tar:
            tar.extractall()
    finally:
        # Remove the temporary file
        os.remove(tar_file.name)

import urllib.parse
safe_urlparse = urllib.parse.urlparse  # Reassign the function to use the secure version
