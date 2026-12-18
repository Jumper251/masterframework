const fs = require('fs');
const tar = require('tar');
const path = require('path');

const extractTarArchive = (archivePath) => {
  const extractPath = path.join('/tmp', 'unpack');

  // Ensure the extraction directory exists
  if (!fs.existsSync(extractPath)) {
    fs.mkdirSync(extractPath, { recursive: true });
  }

  // Extract the tar archive
  tar.extract({
    file: archivePath,
    C: extractPath
  })
  .then(() => console.log('Extraction completed'))
  .catch(err => console.error('Error extracting archive:', err));
};

// Example usage
const archivePath = '/path/to/archive.tar.gz';
extractTarArchive(archivePath);
