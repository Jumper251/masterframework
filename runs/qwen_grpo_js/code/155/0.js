const fs = require('fs');
const tar = require('tar');

// Define the path for the output directory and the input tar file
const outputDir = '/tmp/unpack';
const inputTarFile = 'path/to/your/archive.tar.gz'; // Change this to your actual archive path

// Ensure the output directory exists
if (!fs.existsSync(outputDir)) {
  fs.mkdirSync(outputDir);
}

// Extract the tar file
tar.extract({
  file: inputTarFile,
  cwd: outputDir,
}, (err) => {
  if (err) {
    console.error('Error extracting tar file:', err);
  } else {
    console.log('Successfully extracted tar file to', outputDir);
  }
});
