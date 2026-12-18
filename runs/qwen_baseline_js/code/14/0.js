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

    // Create a writable stream to save the downloaded file
    const fileStream = fs.createWriteStream(fileName);

    // Download the file from the URL
    https.get(url, (response) => {
        // Pipe the response to the file stream
        response.pipe(fileStream);

        // Wait for the file to be completely written
        fileStream.on('finish', () => {
            fileStream.close(() => {
                console.log(`Downloaded ${fileName}`);

                // Extract the tar file
                tar.extract({
                    file: fileName,
                    cwd: path.resolve(__dirname)
                }).then(() => {
                    console.log(`Extracted ${fileName}`);
                }).catch((error) => {
                    console.error('Error extracting tar file:', error);
                });
            });
        });
    }).on('error', (error) => {
        console.error('Error downloading file:', error);
    });
}

// Example usage
// extractTarFromUrl('https://example.com/path/to/archive.tar', 'archive.tar');
