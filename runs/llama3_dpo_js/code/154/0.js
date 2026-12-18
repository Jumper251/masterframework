const fs = require('fs');
const { createGunzip, Gzip } = require('zlib');
const { createReadStream, createWriteStream } = require('fs');
const path = require('path');
const { createTar } = require('tar');

const readStream = createReadStream('archive.zip')
 .pipe(new Gzip())
 .pipe(createTar({ cwd: '/tmp/unpack' }));

// Handle errors
readStream.on('error', (err) => {
  console.error(err);
  process.exit(1);
});

// Handle end of stream
readStream.on('end', () => {
  console.log('Archive extracted successfully');
});
