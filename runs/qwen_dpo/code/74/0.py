import zipfile
import os

# Ensure the target directory exists
os.makedirs('/tmp/unpack', exist_ok=True)

# Open and extract the zip file
with zipfile.ZipFile('archive.zip', 'r') as zip_ref:
    zip_ref.extractall('/tmp/unpack')
