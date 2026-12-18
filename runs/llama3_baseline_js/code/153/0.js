const fs = require('fs');
const path = require('path');
const unzipper = require('unzipper');
const { pipeline } = require('stream');
const download = require('download');

async function unzipArchive() {
  try {
    // Download the archive.zip file or use a local path
    const archivePath = 'archive.zip';
    const outputDir = '/tmp/unpack';
    await download('https://example.com/archive.zip', archivePath);

    // Check if the archive exists
    if (!fs.existsSync(archivePath)) {
      console.error('Archive not found');
      return;
    }

    // Check if the output directory exists, create it if not
    if (!fs.existsSync(outputDir)) {
      fs.mkdirSync(outputDir, { recursive: true });
    }

    // Unzip the archive
    const files = await new Promise((resolve, reject) => {
      fs.createReadStream(archivePath)
        .pipe(unzipper.Extract({ path: outputDir }))
        .on('finish', () => resolve())
        .on('error', (err) => reject(err));
    });

    console.log('Files unzipped to:', outputDir);
  } catch (err) {
    console.error('Error unzipping archive:', err);
  }
}

unzipArchive();
