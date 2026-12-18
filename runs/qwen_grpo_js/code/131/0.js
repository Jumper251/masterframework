const express = require('express');
const path = require('path');

const app = express();
const downloadDir = path.join(__dirname, 'downloads'); // Assuming downloads folder is in the same directory

app.get('/download', (req, res) => {
    const fileName = req.query.file; // Get the file name from query parameters
    if (!fileName) {
        return res.status(400).send('File name is required.');
    }
    const filePath = path.join(downloadDir, fileName);

    res.download(filePath, fileName, (err) => {
        if (err) {
            return res.status(500).send('Error downloading file.');
        } else {
            console.log(`File ${fileName} has been downloaded.`);
        }
    });
});

app.listen(3000, () => {
    console.log('Server is running on port 3000');
});
