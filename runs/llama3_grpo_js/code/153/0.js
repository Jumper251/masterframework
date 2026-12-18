const fs = require('fs');
const unzipper = require('unzipper');
const path = require('path');

const archivePath = 'path/to/archive.zip';
const unpackDirectory = 'path/to/unpack';

// Check if the unpack directory exists, create it if not
fs.mkdirSync(path.join(__dirname, unpackDirectory), { recursive: true });

// Read the archive file
fs.createReadStream(archivePath)
 .pipe(unzipper.Extract({ path: path.join(__dirname, unpackDirectory) }))
 .on('finish', () => {
    console.log('Archive unpacked successfully');
  })
 .on('error', (error) => {
    console.error('Error unpacking archive:', error);
  });
