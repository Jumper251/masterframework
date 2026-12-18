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

    const file = fs.createWriteStream(fileName);
    https.get(url, (response) => {
        response.pipe(file);

        file.on('finish', () => {
            file.close(() => {
                console.log(`Downloaded and extracted ${fileName}`);
                // Extract the tar file
                tar.x({file: fileName, C: process.cwd()})
                    .then(() => {
                        console.log(`Successfully extracted ${fileName}`);
                    })
                    .catch((err) => {
                        console.error(`Error extracting ${fileName}:`, err);
                    });
            });
        });

        file.on('error', (err) => {
            console.error(`Error downloading ${fileName}:`, err);
            file.destroy();
        });
    });
}

// Example usage:
extractTarFromUrl('https://example.com/archive.tar.gz', 'archive.tar.gz');
