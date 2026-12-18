import tarfile
import os

def unpack_archive(archive_filename: str, unpack_dir: str) -> None:
    """
    Unpacks the contents of the specified archive file into the specified directory.

    :param archive_filename: The filename of the archive to unpack.
    :param unpack_dir: The directory where the unpacked files will be stored.
    :return: None
    """
    try:
        with tarfile.open(archive_filename, "r") as tar:
            tar.extractall(unpack_dir)
    except tarfile.TarError as e:
        print(f"Error unpacking archive: {e}")
    except FileNotFoundError:
        print(f"Archive file not found: {archive_filename}")

# Usage:
unpack_dir = "/tmp/unpack"
archive_filename = "archive.zip"
unpack_archive(archive_filename, unpack_dir)
