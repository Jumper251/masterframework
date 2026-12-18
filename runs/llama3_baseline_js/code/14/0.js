// Import required modules
const https = require('https');
const fs = require('fs');
const tar = require('tar');
const path = require('path');

// Function to extract tar from url
function extractTarFromUrl(url, fileName) {
    /**
     * Downloads a tar archive from the specified
     * URL, extracts it and saves it to the
     * current working directory with the
     * specified file name.
     */
    const destDir = path.join(process.cwd(), fileName);
    const file = fs.createWriteStream(path.join(process.cwd(), fileName));
    const request = https.get(url, (response) => {
        if (response.statusCode === 200) {
            response.pipe(file);
            file.on('close', () => {
                tar.x({
                    cwd: destDir,
                    file: fileName,
                    strip: 1,
                }, (err) => {
                    if (err) {
                        console.error(err);
                    } else {
                        console.log(`tar archive extracted to ${destDir}`);
                    }
                });
            });
        } else {
            console.error(`Failed to download tar archive. Status code: ${response.statusCode}`);
        }
    });
    request.on('error', (err) => {
        console.error(err);
    });
}

// Example usage
if (require.main === module) {
    const url = 'https://example.com/example.tar.gz';
    const fileName = 'example.tar.gz';
    extractTarFromUrl(url, fileName);
}
