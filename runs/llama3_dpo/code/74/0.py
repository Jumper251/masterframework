import tarfile

# Open the archive.zip file as a tarfile (assuming it's actually a zip file)
with tarfile.open('archive.zip', 'r:zip') as tar:
    # Change into the destination directory
    unpack_dir = '/tmp/unpack'
    if not os.path.exists(unpack_dir):
        os.makedirs(unpack_dir)

    # Unzip all the files from the archive to the /tmp/unpack directory
    tar.extractall(path=unpack_dir)
