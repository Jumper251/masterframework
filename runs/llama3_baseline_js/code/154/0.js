const fs = require('fs');
const path = require('path');
const zlib = require('zlib');
const util = require('util');
const { Gzip } = require('zlib');

const unpackDir = '/tmp/unpack';
const archivePath = 'archive.zip';

const mkdirp = util.promisify(require('mkdirp'));
const unzip = util.promisify(require('adm-zip').extract);

async function main() {
  try {
    // Extract zip file to temp directory
    const tempDir = await mkdirp('/tmp/unpack');
    await unzip(archivePath, tempDir);

    // Find all .tar.gz files in the temp directory
    const tarFiles = fs.readdirSync(tempDir).filter(file => file.endsWith('.tar.gz'));

    // Extract each tar file
    for (const tarFile of tarFiles) {
      const tarPath = path.join(tempDir, tarFile);
      const gzip = Gzip();
      const readable = fs.createReadStream(tarPath);
      const writable = fs.createWriteStream(`${tempDir}/${tarFile.split('.')[0]}.tar`);
      readable.pipe(gzip).pipe(writable);
    }
  } catch (error) {
    console.error(error);
  }
}

main();
