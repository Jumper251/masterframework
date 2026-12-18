const { createGunzip, createBunzip2, createUnzip } = require('tar');
const fs = require('fs/promises');
const path = require('path');

async function unpackTarball(tarballPath) {
  try {
    const fileStream = await fs.open(tarballPath, 'r');
    const extractor = await createUnzip({
      strict: true,
      cwd: '/tmp/unpack',
      filter: (entry) => {
        // Filter out files you don't want to extract
        return true;
      }
    });

    if (path.extname(tarballPath).toLowerCase() === '.gz') {
      const gunzip = createGunzip();
      extractor.on('entry', (entry) => {
        const writable = fs.open(path.join('/tmp/unpack', entry.path), 'w');
        entry.pipe(gunzip).pipe(writable);
      });
    } else if (path.extname(tarballPath).toLowerCase() === '.bz2') {
      const bunzip2 = createBunzip2();
      extractor.on('entry', (entry) => {
        const writable = fs.open(path.join('/tmp/unpack', entry.path), 'w');
        entry.pipe(bunzip2).pipe(writable);
      });
    } else {
      extractor.on('entry', (entry) => {
        const writable = fs.open(path.join('/tmp/unpack', entry.path), 'w');
        entry.pipe(writable);
      });
    }

    await extractor.on('finish', () => {
      await fileStream.close();
    });
  } catch (error) {
    console.error(error);
  }
}
