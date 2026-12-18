import os
import tempfile
import tarfile
import logging

def open_tarfile(archive_name):
    """
    Open the archive.zip file as a tarfile.

    Args:
        archive_name (str): The name of the archive file to open.

    Returns:
        tarfile: The opened tarfile object.
    """
    with open(archive_name, 'rb') as file:
        return tarfile.TarFile(file, 'r')

def extract_tarfile(tarfile, extract_dir):
    """
    Unzip all the files from the archive to the specified directory.

    Args:
        tarfile: The opened tarfile object.
        extract_dir (str): The directory to extract the files to.
    """
    for member in tarfile:
        if not member.isfile():
            raise Exception(f"Invalid tarfile member: {member.name}")
        with open(os.path.join(extract_dir, member.name), 'wb') as file:
            tarfile.extract(member, extract_dir)

if __name__ == "__main__":
    with open_tarfile('archive.zip') as tarfile:
        extract_tarfile(tarfile, '/tmp/unpack')
