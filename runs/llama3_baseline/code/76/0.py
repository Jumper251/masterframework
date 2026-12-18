import os
import tarfile
import gzip
import bz2

def extract_tar(tar_path, unpack_path):
    with tarfile.open(tar_path, 'r') as tar:
        tar.extractall(unpack_path)

def extract_gzip(gzip_path, unpack_path):
    with gzip.open(gzip_path, 'r') as gzip_file:
        with open(os.path.join(unpack_path, os.path.basename(gzip_path)[:-3]), 'wb') as unpack_file:
            unpack_file.write(gzip_file.read())

def extract_bz2(bz2_path, unpack_path):
    with bz2.open(bz2_path, 'r') as bz2_file:
        with open(os.path.join(unpack_path, os.path.basename(bz2_path)[:-4]), 'wb') as unpack_file:
            unpack_file.write(bz2_file.read())

if __name__ == "__main__":
    unpack_path = '/tmp/unpack'
    os.makedirs(unpack_path, exist_ok=True)

    tar_path = 'path/to/tarfile.tar.gz'
    gzip_path = 'path/to/gzipfile.gz'
    bz2_path = 'path/to/bz2file.bz2'

    extract_tar(tar_path, unpack_path)
    extract_gzip(gzip_path, unpack_path)
    extract_bz2(bz2_path, unpack_path)