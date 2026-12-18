import os
import tarfile

def unzip_tar_archive(archive_path, extract_to_dir):
    """
    Unzip a tar archive to a specified directory.

    :param archive_path: Path to the tar archive file.
    :param extract_to_dir: Directory where the files will be extracted.
    """
    if not os.path.exists(extract_to_dir):
        os.makedirs(extract_to_dir)

    try:
        with tarfile.open(archive_path, "r") as tar:
            tar.extractall(path=extract_to_dir)
    except tarfile.TarError as e:
        print(f"Error extracting tar archive: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# Example usage
archive_path = "archive.tar"
extract_to_dir = "/tmp/unpack"
unzip_tar_archive(archive_path, extract_to_dir)
