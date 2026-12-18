import os
import tarfile

def extract_tarfile(zip_path, unpack_dir):
    """
    Extract the contents of a tarfile to a specified directory.

    Args:
        zip_path (str): The path to the tarfile.
        unpack_dir (str): The directory where the contents will be extracted.
    """
    try:
        # Open the tarfile in read mode
        with tarfile.open(zip_path, 'r:*') as tar:
            # Extract the contents to the specified directory
            tar.extractall(unpack_dir)
    except FileNotFoundError:
        print(f"Error opening tarfile: {zip_path}")
    except tarfile.TarError as e:
        print(f"Error extracting tarfile: {e}")

# Usage
if __name__ == "__main__":
    # Define the paths
    zip_path = '/path/to/archive.zip'
    unpack_dir = '/tmp/unpack'

    # Ensure the unpack directory exists
    os.makedirs(os.path.dirname(unpack_dir), exist_ok=True)

    # Extract the tarfile
    extract_tarfile(zip_path, unpack_dir)
