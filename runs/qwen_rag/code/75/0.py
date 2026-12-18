import os
import tarfile
import tempfile

def extract_tar_archive(archive_path: str, extract_to: str) -> None:
    """
    Extracts all files from a tar archive to a specified directory.

    :param archive_path: Path to the tar archive file.
    :param extract_to: Directory where the files should be extracted.
    """
    # Ensure the extraction directory exists
    if not os.path.exists(extract_to):
        os.makedirs(extract_to)

    # Open the tar archive
    with tarfile.open(archive_path, "r") as tar:
        # Safely extract all files to the specified directory
        tar.extractall(path=extract_to)

# Example usage
archive_path = "/path/to/archive.tar"
extract_to = "/tmp/unpack"
extract_tar_archive(archive_path, extract_to)
