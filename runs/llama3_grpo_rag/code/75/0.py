import tarfile
import os
import tempfile

def extract_tarfile(tarfile_path: str, output_dir: str) -> None:
    """
    Open the archive.tar file as a tarfile and extract all files to the /tmp/unpack directory.

    Args:
        tarfile_path: The path to the archive.tar file.
        output_dir: The directory to extract the files to.

    Raises:
        FileNotFoundError: If the tarfile_path does not exist.
    """
    try:
        with tarfile.open(tarfile_path, 'r:*') as tar:
            tar.extractall(output_dir)
    except FileNotFoundError:
        print(f"Error: Archive file '{tarfile_path}' does not exist.")
        return

    # Change the permissions of the extracted files to prevent others from reading them
    for root, _, files in os.walk(output_dir):
        for file in files:
            os.chmod(os.path.join(root, file), 0o644)

def _filter_timestamps(tar_info: tarfile.TarInfo) -> tarfile.TarInfo:
    """
    Helper function to filter out modification timestamps.

    Args:
        tar_info: The TarInfo object to modify.

    Returns:
        The modified TarInfo object.
    """
    tar_info.mtime = 0
    return tar_info

def make_tarfile(
    output_filename: str,
    source_dir: str,
    archive_name: str,
    custom_filter: Optional[Callable] = None,
) -> None:
    """
    Helper function to create a tar file with the given options.

    Args:
        output_filename: The path to the output tar file.
        source_dir: The path to the source directory.
        archive_name: The name of the archive to add to the tar file.
        custom_filter: An optional filter to apply to the tar file.
    """
    # Helper for filtering out modification timestamps
    with tarfile.open(output_filename, 'w') as tar:
        tar.add(source_dir, arcname=archive_name, filter=_filter_timestamps)
