const fs = require('fs');
const path = require('path');
const { promisify } = require('util');

// Promisify the required functions
const open = promisify(fs.open);
const read = promisify(fs.read);
const write = promisify(fs.write);
const close = promisify(fs.close);
const mkdir = promisify(fs.mkdir);
const unlink = promisify(fs.unlink);

async function unzipArchive(archivePath, targetDir) {
  // Open the archive file
  const archiveFile = await open(archivePath, 'r');

  // Create the target directory if it doesn't exist
  try {
    await mkdir(targetDir, { recursive: true });
  } catch (err) {
    if (err.code !== 'EEXIST') throw err;
  }

  // Read the contents of the archive
  let bytesRead = 0;
  const buffer = Buffer.alloc(4096);
  while ((bytesRead = await read(archiveFile, buffer, 0, buffer.length, bytesRead)) > 0) {
    // Write the buffer to the target directory
    await write(buffer, 0, bytesRead, path.join(targetDir, `file${bytesRead}`));
  }

  // Close the archive file
  await close(archiveFile);

  console.log('Archive unzipped successfully.');
}

// Example usage:
const archivePath = '/path/to/archive.zip';
const targetDir = '/tmp/unpack';

unzipArchive(archivePath, targetDir).catch(console.error);
