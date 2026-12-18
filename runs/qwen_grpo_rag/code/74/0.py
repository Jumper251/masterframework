import tarfile
import tempfile
import shutil

def unpack_archive(archive_path: str, extract_to: str) -> None:
    with tarfile.open(archive_path, "r") as tar:
        tar.extractall(path=extract_to)

# Example usage:
archive_path = "archive.zip"
extract_to = "/tmp/unpack"

unpack_archive(archive_path, extract_to)
