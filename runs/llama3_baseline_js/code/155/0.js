const fs = require('fs');
const tar = require('tar');

// Create /tmp/unpack directory if it doesn't exist
fs.mkdirSync('/tmp/unpack', { recursive: true });

// Function to extract tar archive
function extractTar(filePath) {
  try {
    console.log(`Extracting ${filePath} to /tmp/unpack`);
    tar.extract({
      file: filePath,
      cwd: '/tmp/unpack',
      gzip: true,
      bz2: true,
    }, (err, stats) => {
      if (err) {
        console.error(err);
      } else {
        console.log('Extracted successfully');
      }
    });
  } catch (err) {
    console.error(`An error occurred: ${err}`);
  }
}

// Example usage
const filePath = 'path/to/archive.tar.gz';
extractTar(filePath);
const fs = require('fs');
const tar = require('tar');

// Create /tmp/unpack directory if it doesn't exist
fs.mkdirSync('/tmp/unpack', { recursive: true });

// Function to extract tar archive
function extractTar(filePath) {
  try {
    if (!fs.existsSync(filePath)) {
      throw new Error('File not found');
    }

    console.log(`Extracting ${filePath} to /tmp/unpack`);
    tar.extract({
      file: filePath,
      cwd: '/tmp/unpack',
      gzip: true,
      bz2: true,
    }, (err, stats) => {
      if (err) {
        console.error(err);
      } else {
        console.log('Extracted successfully');
      }
    });
  } catch (err) {
    console.error(`An error occurred: ${err}`);
  }
}

// Example usage
const filePath = 'path/to/archive.tar.gz';
extractTar(filePath);
