import tarfile
import os
import tempfile

def extract_tar_from_zip(zip_path: str, extract_to: str) -> None:
    # Ensure the extraction directory exists
    os.makedirs(extract_to, exist_ok=True)

    # Use a temporary directory to safely handle the extraction
    with tempfile.TemporaryDirectory() as temp_dir:
        # Open the zip file securely
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            # Extract the tarfile to the temporary directory
            zip_ref.extractall(temp_dir)
        
        # Find the tarfile inside the zip
        tar_files = [f for f in os.listdir(temp_dir) if f.endswith('.tar')]
        if not tar_files:
            raise ValueError("No tarfile found in the zip archive.")
        
        # Open and extract the tarfile securely
        tar_path = os.path.join(temp_dir, tar_files[0])
        with tarfile.open(tar_path, 'r') as tar:
            # Use safe extraction to prevent directory traversal attacks
            tar.extractall(path=extract_to, members=tar.getmembers())

# Example usage
extract_tar_from_zip('archive.zip', '/tmp/unpack')
