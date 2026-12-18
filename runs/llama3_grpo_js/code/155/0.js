const fs = require('fs');
const tar = require('tar');

// Set the path to the tar file
const tarFilePath = 'path/to/archive.tar.gz';

// Set the path to the temporary directory
const tmpDir = '/tmp/unpack';

// Create the temporary directory
fs.mkdirSync(tmpDir);

// Extract the tar file
tar.extract({
  file: tarFilePath,
  cwd: tmpDir,
}, (err) => {
  if (err) {
    console.error('Error extracting tar file:', err);
    return;
  }

  // List the extracted files
  const files = fs.readdirSync(tmpDir);
  console.log('Extracted files:');
  files.forEach((file) => {
    console.log(file);
  });
});
