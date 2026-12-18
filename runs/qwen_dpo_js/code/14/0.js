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

    const filePath = path.join(process.cwd(), fileName);

    return new Promise((resolve, reject) => {
        const fileStream = fs.createWriteStream(filePath);

        https.get(url, (response) => {
            if (response.statusCode !== 200) {
                return reject(new Error(`Failed to download file: ${response.statusCode}`));
            }

            response.pipe(fileStream);

            fileStream.on('finish', () => {
                fileStream.close(() => {
                    tar.extract({
                        file: filePath,
                        cwd: process.cwd()
                    }, (err) => {
                        if (err) {
                            return reject(err);
                        }
                        resolve();
                    });
                });
            });
        }).on('error', (err) => {
            fs.unlink(filePath, () => reject(err));
        });

        fileStream.on('error', (err) => {
            fs.unlink(filePath, () => reject(err));
        });
    });
}
