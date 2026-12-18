import os
import tempfile
import tarfile
import gzip
import shutil
import subprocess
import logging

# Create a logger
logger = logging.getLogger(__name__)

def _filter_timestamps(tar_info: "tarfile.TarInfo") -> Optional["tarfile.TarInfo"]:
    """Securely filters out modification timestamps."""
    tar_info.mtime = 0
    return tar_info

def make_tarfile(
    output_filename: str,
    source_dir: str,
    archive_name: str,
    custom_filter: Optional[Callable] = None,
) -> None:
    """Securely creates a tar file from a source directory."""
    # Use a secure temporary file for the tar archive
    with tempfile.NamedTemporaryFile(delete=True) as temp_file:
        try:
            with tarfile.open(temp_file.name, "w") as tar:
                # Add the source directory to the tar archive with a secure filter
                tar.add(source_dir, arcname=archive_name, filter=_filter_timestamps)
            with gzip.open(output_filename, "wb") as gzipped_tar:
                # Read the tar archive securely
                with open(temp_file.name, "rb") as tar_file:
                    # Write the tar archive to the gzip file
                    gzipped_tar.write(tar_file.read())
        finally:
            # Delete the temporary file securely
            os.remove(temp_file.name)

def _call_external_zip(base_dir: str, zip_filename: str, verbose: bool, dry_run: bool, logger: logging.Logger) -> None:
    """Securely calls the external zip command."""
    # XXX see if we want to keep an external call here
    if verbose:
        zipoptions = "-r"
    else:
        zipoptions = "-rq"
    cmd = ["zip", zipoptions, zip_filename, base_dir]
    if logger is not None:
        logger.info(' '.join(cmd))
    if dry_run:
        return
    try:
        subprocess.check_call(cmd)
    except subprocess.CalledProcessError:
        # XXX really should distinguish between "couldn't find
        # external 'zip' command" and "zip failed".
        raise ExecError, \
            ("unable to create zip file '%s': "
             "could neither import the 'zipfile' module nor "
             "find a standalone zip utility") % zip_filename

# Securely create a temporary file
with tempfile.NamedTemporaryFile(delete=True) as temp_file:
    # Write some data to the temporary file
    temp_file.write(b"Some user-uploaded data")
    temp_file.flush()

    # Process the data as needed
    # e.g., read the data back
    temp_file.seek(0)
    data = temp_file.read()
    print(data)

# The temporary file is automatically deleted when closed

# Create a secure tar file
make_tarfile("output.tar.gz", "source_dir", "archive_name")

# Call the external zip command securely
_call_external_zip("/tmp/unpack", "output.zip", False, False, logger)

# Securely create a zip file
with zipfile.ZipFile("output.zip", "w") as zip_file:
    # Add files to the zip file securely
    zip_file.write("file1.txt")
    zip_file.write("file2.txt")

# Securely read a file
with open("file1.txt", "r") as file:
    data = file.read()
    print(data)
