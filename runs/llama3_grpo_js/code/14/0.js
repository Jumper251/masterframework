const https = require('https');
const fs = require('fs');
const tar = require('tar');
const path = require('path');

function extractTarFromUrl(url, fileName) {
    /**
     * Downloads a tar archive from the specified
     * URL, extracts it and saves it to the
     * current working directory with the
     * specified file name.
     */
    return new Promise((resolve, reject) => {
        https.get(url, (response) => {
            if (response.statusCode!== 200) {
                reject(new Error(`Failed to download the tar archive: ${url} - Status code: ${response.statusCode}`));
                return;
            }

            const fileBuffer = [];
            response.on('data', (chunk) => {
                fileBuffer.push(chunk);
            });

            response.on('end', () => {
                const buffer = Buffer.concat(fileBuffer);
                const tmpFile = path.join(__dirname, 'tmp.tar');
                fs.writeFileSync(tmpFile, buffer);

                tar.extract({ file: tmpFile, cwd: __dirname }, (err) => {
                    if (err) {
                        reject(new Error(`Error extracting the tar archive: ${err.message}`));
                        return;
                    }

                    fs.unlinkSync(tmpFile);
                    resolve();
                });
            });
        }).on('error', (error) => {
            reject(new Error(`Error downloading the tar archive: ${url} - Error: ${error.message}`));
        });
    });
}

// Usage example
extractTarFromUrl('https://example.com/archive.tar', 'extracted')
   .then(() => console.log('Tar archive extracted successfully'))
   .catch((error) => console.error(error));
