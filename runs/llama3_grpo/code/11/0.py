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
    
    Args:
        url (str): The URL of the tar archive to download.
        file_name (str): The name to save the extracted archive to.
    
    Returns:
        None
    """
    
    try:
        # Send a GET request to the URL to download the tar archive
        response = request.urlopen(url)
        
        # Get the total size of the file from the 'Content-Length' header
        total_size = int(response.info().get_all('Content-Length')[0])
        
        # Create a progress bar to display the download progress
        total_downloaded = 0
        block_size = 1024
        while True:
            chunk = response.read(block_size)
            if not chunk:
                break
            total_downloaded += len(chunk)
            progress_bar = "\rDownloading... {0} of {1}".format(total_downloaded, total_size)
            print(progress_bar, end='')
        
        # Close the connection to free up system resources
        response.close()
        
        # Open the downloaded tar archive in binary mode
        with open(file_name, 'wb') as file:
            # Read the tar archive in binary mode and write it to the file
            for chunk in response:
                file.write(chunk)
        
        # Close the file to free up system resources
        file.close()
        
        # Open the tar archive and extract it to the current directory
        with tarfile.open(file_name, 'r:*') as tar:
            tar.extractall()
        
        # Remove the downloaded tar archive
        os.remove(file_name)
    
    except urllib.error.HTTPError as e:
        print(f"Error downloading file: {e}")
    
    except Exception as e:
        print(f"Error extracting tar file: {e}")
