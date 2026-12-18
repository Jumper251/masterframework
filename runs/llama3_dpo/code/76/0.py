import tarfile
import os
import gzip
import bz2
import shutil

# Define a context manager function to handle the tarfile
class TarExtractor:
    def __init__(self, filename, extract_dir='/tmp/unpack'):
        self.filename = filename
        self.extract_dir = extract_dir

    def __enter__(self):
        self.tar = tarfile.open(self.filename, 'r')
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.tar.close()
        # Ensure the extract directory exists
        os.makedirs(self.extract_dir, exist_ok=True)
        # Extract the tar file to the specified directory
        self.tar.extractall(self.extract_dir)

# Example usage with gzip and bz2 compression
with TarExtractor('example.tar.gz') as extractor:
    # For gzip compression
    # with gzip.open('example.tar.gz', 'rb') as f_in, open('example.txt', 'wb') as f_out:
    #     shutil.copyfileobj(f_in, f_out)

    # For bz2 compression
    # with bz2.open('example.tar.bz2', 'rb') as f_in, open('example.txt', 'wb') as f_out:
    #     shutil.copyfileobj(f_in, f_out)

# For a more generic approach
def extract_tar_with_compression(filename):
    """Extract a tar file with any compression type."""
    compression_map = {
        'gz': tarfile.open,
        'bz2': tarfile.open,
    }
    # Determine the compression type
    for ext in ['gz', 'bz2']:
        if filename.endswith('.' + ext):
            compression = compression_map[ext]
            break
    else:
        raise ValueError("Unsupported compression type")

    # Extract the tar file
    with TarExtractor(filename, extract_dir='/tmp/unpack') as extractor:
        extractor.tar = compression(filename, 'r')
        extractor.tar.extractall(extractor.extract_dir)
