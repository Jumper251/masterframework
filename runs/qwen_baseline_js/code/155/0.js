const fs = require('fs');
const tar = require('tar');
const path = require('path');

async function unpackTarArchive(archivePath) {
  const tempDir = '/tmp/unpack';

  // Ensure the temp directory exists
  if (!fs.existsSync(tempDir)) {
    fs.mkdirSync(tempDir, { recursive: true });
  }

  try {
    await tar.x({
      file: archivePath,
      C: tempDir
    });

    console.log(`Archive ${archivePath} has been successfully unpacked to ${tempDir}`);
  } catch (error) {
    console.error(`Error unpacking archive ${archivePath}:`, error);
  }
}

// Example usage
const archivePath = 'path/to/your/archive.tar.gz';
unpackTarArchive(archivePath);
