import os
import tarfile
import gzip
import tempfile
from typing import Optional, Callable

def make_tarfile(
    output_filename: str,
    source_dir: str,
    archive_name: str,
    custom_filter: Optional[Callable] = None,
) -> None:
    # Helper for filtering out modification timestamps
    def _filter_timestamps(tar_info: "tarfile.TarInfo") -> Optional["tarfile.TarInfo"]:
        tar_info.mtime = 0
        return tar_info if custom_filter is None else custom_filter(tar_info)

    # Sanitize the output filename to prevent directory traversal attacks
    safe_output_filename = os.path.abspath(os.path.join(os.getcwd(), output_filename))
    if not safe_output_filename.startswith(os.getcwd()):
        raise ValueError("Output filename is outside the allowed directory")

    descriptor, unzipped_filename = tempfile.mkstemp(dir=os.getcwd(), prefix='safe_', suffix='.tar')
    try:
        with tarfile.open(unzipped_filename, "w") as tar:
            tar.add(source_dir, arcname=os.path.basename(archive_name), filter=_filter_timestamps)
        # When gzipping the tar, don't include the tar's filename or modification time in the
        # zipped archive (see https://docs.python.org/3/library/gzip.html#gzip.GzipFile)
        with gzip.GzipFile(
            filename="", fileobj=open(safe_output_filename, "wb"), mode="wb", mtime=0
        ) as gzipped_tar, open(unzipped_filename, "rb") as tar_file:
            gzipped_tar.write(tar_file.read())
    finally:
        os.close(descriptor)
        os.remove(unzipped_filename)
