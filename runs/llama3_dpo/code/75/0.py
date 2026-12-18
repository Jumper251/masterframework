import tarfile

# Open the archive as a tarfile
with tarfile.open('archive.zip', 'r:zip') as tar:
    # Change the working directory to the target extraction path
    with tar.extractall(path='/tmp/unpack') as tar:
        pass  # The extractall method is a context manager and does not require explicit call
import tarfile

# Open the archive as a tarfile
with tarfile.open('archive.zip', 'r:gz', fileobj=None) as tar:
    # Change the working directory to the target extraction path
    tar.extractall(path='/tmp/unpack')
