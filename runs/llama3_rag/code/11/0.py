import json
import urllib.request as request
import tarfile
import os
import gzip
import shutil
import tempfile

def _filter_timestamps(tar_info: "tarfile.TarInfo") -> Optional["tarfile.TarInfo"]:
    tar_info.mtime = 0
    return tar_info

def extract_tar_from_url(url: str, file_name: str) -> None:
    """
    Downloads a tar archive from the specified
    URL, extracts it and saves it to the
    current working directory with the
    specified file name.
    """
    try:
        # Download the tar archive
        with request.urlopen(url) as response, open(file_name, 'wb') as out_file:
            shutil.copyfileobj(response, out_file)

        # Create a temporary file to store the unzipped tar archive
        with tempfile.NamedTemporaryFile() as tmp_file:
            with tarfile.open(tmp_file.name, 'r') as tar:
                tar.extractall()

            # Create a new tar archive without modification timestamps
            with tarfile.open(file_name, 'w') as new_tar:
                new_tar.add(tmp_file.name, arcname=os.path.basename(tmp_file.name), filter=_filter_timestamps)
    except Exception as e:
        print(f"Error extracting tar archive: {e}")
