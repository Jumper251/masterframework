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
    # Send HTTP GET request to the specified URL
    response = request.urlopen(url)
    
    # Check if the response was successful
    if response.getcode() != 200:
        print("Failed to download the file")
        return
    
    # Get the file extension from the file name
    file_extension = file_name.split(".")[-1]
    
    # Get the file name without the extension
    file_name_without_extension = file_name.split(".")[0]
    
    # Save the downloaded file to the current working directory
    with open(file_name, "wb") as file:
        file.write(response.read())
        
    # Check if the downloaded file is a tar archive
    try:
        # Try to open the downloaded file as a tar archive
        with tarfile.open(file_name) as tar:
            # Extract the tar archive to the current working directory
            tar.extractall()
            
            # Print a success message
            print(f"Successfully extracted {file_name_without_extension} from {url}")
            
            # Remove the downloaded tar archive
            os.remove(file_name)
            
    except tarfile.TarError:
        # If the downloaded file is not a tar archive, print an error message
        print(f"Failed to extract {file_name}. It's not a valid tar archive.")
        
        # Remove the downloaded file
        os.remove(file_name)

# Example usage
extract_tar_from_url("https://example.com/archive.tar.gz", "archive.tar.gz")