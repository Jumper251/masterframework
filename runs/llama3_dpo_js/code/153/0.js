const fs = require('fs/promises');
const path = require('path');
const { unzipSync } = require('unzipper');

async function unzipArchive(archivePath, outputDir) {
  try {
    const file = await fs.readFile(archivePath);
    const files = await unzipper.Open.buffer(file).promise();
    await Promise.all(files.file.map(async (file) => {
      const filePath = path.join(outputDir, file.path);
      await fs.mkdir(path.dirname(filePath), { recursive: true });
      await fs.writeFile(filePath, file.buffer);
    }));
  } catch (error) {
    console.error(error);
  }
}

// Usage
unzipArchive('path/to/archive.zip', '/tmp/unpack');
