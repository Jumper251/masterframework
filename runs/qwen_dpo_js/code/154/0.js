const fs = require('fs');
const path = require('path');
const tar = require('tar');
const unzipper = require('unzipper');

const archivePath = 'archive.zip';
const extractPath = '/tmp/unpack';

// Ensure the extraction directory exists
if (!fs.existsSync(extractPath)) {
  fs.mkdirSync(extractPath);
}

// First, unzip the .zip file to a temporary directory
const tempDir = fs.mkdtempSync(path.join(os.tmpdir(), 'unzip-'));

fs.createReadStream(archivePath)
  .pipe(unzipper.Extract({ path: tempDir }))
  .on('close', () => {
    // Now, untar all files in the temporary directory to the target directory
    tar.x({
      file: path.join(tempDir, '*.tar'), // Assuming there's at least one .tar file
      C: extractPath
    }).then(() => {
      // Clean up the temporary directory
      fs.rmSync(tempDir, { recursive: true });
      console.log('Extraction complete.');
    }).catch(err => {
      console.error('Error during extraction:', err);
    });
  })
  .on('error', err => {
    console.error('Error during unzip:', err);
  });
