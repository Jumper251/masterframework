const fs = require('fs');
const path = require('path');
const tar = require('tar');
const zlib = require('zlib');

const archivePath = 'archive.zip';
const extractPath = '/tmp/unpack';

// Ensure the extraction directory exists
if (!fs.existsSync(extractPath)) {
  fs.mkdirSync(extractPath);
}

// Read the zip file and pipe it through unzipper to extract
const unzipper = require('unzipper');

fs.createReadStream(archivePath)
  .pipe(unzipper.Extract({ path: extractPath }))
  .on('close', () => {
    console.log('Extraction complete');
  })
  .on('error', (err) => {
    console.error('Error during extraction:', err);
  });
