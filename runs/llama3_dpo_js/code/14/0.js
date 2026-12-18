// Import required modules
const https = require('https');
const fs = require('fs');
const tar = require('tar');
const path = require('path');

// Function to extract a tar archive from a URL
function extractTarFromUrl(url, fileName) {
    /**
     * Downloads a tar archive from the specified
     * URL, extracts it and saves it to the
     * current working directory with the
     * specified file name.
     *
     * @param {string} url - URL of the tar archive
     * @param {string} fileName - desired file name of the extracted archive
     * @returns {Promise<void>}
     */
    return new Promise((resolve, reject) => {
        // Create a writable stream for the file
        const file = fs.createWriteStream(path.join(process.cwd(), fileName));

        // Download the file from the URL
        https.get(url, (response) => {
            if (response.statusCode!== 200) {
                reject(new Error(`Failed to download file. Status code: ${response.statusCode}`));
                return;
            }

            // Pipe the response to the file
            response.pipe(file)
               .on('finish', () => {
                    // Extract the tar archive
                    const extractDir = path.join(process.cwd(), fileName);
                    tar.x({
                        file: path.join(process.cwd(), fileName),
                        cwd: process.cwd(),
                        sync: false
                    }, (err) => {
                        if (err) {
                            reject(err);
                            return;
                        }
                        // Remove the tar file
                        fs.unlink(path.join(process.cwd(), fileName), (err) => {
                            if (err) {
                                reject(err);
                                return;
                            }
                            resolve();
                        });
                    });
                })
               .on('error', (err) => {
                    reject(err);
                });
        })
       .on('error', (err) => {
            reject(err);
        });
    });
}
