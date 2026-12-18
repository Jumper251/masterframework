import tarfile
import os
import tempfile

def extract_tarfile(tarfile_path):
    """
    Extract a tarfile to a temporary directory.

    Args:
        tarfile_path (str): The path to the tarfile to extract.
    """
    with tarfile.open(tarfile_path, 'r:*') as tar:
        with tempfile.NamedTemporaryDirectory() as tmp_dir:
            tar.extractall(tmp_dir)

def main():
    # Create a temporary file
    with tempfile.NamedTemporaryDirectory() as tmp_dir:
        # Create a tarfile
        with open('example.tar.gz', 'wb') as f:
            # Add some data to the tarfile
            f.write(b'Hello, world!')

        # Extract the tarfile to the temporary directory
        extract_tarfile('example.tar.gz')

        # Remove the tarfile
        os.remove('example.tar.gz')

if __name__ == '__main__':
    main()
