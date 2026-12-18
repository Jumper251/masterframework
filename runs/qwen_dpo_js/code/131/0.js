const express = require('express');
const path = require('path');
const fs = require('fs');

const app = express();
const staticDir = path.join(__dirname, 'static'); // Assuming the static files are in a directory named 'static'

app.get('/download', (req, res) => {
    const fileName = req.query.filename; // Read the file name from the query parameter

    // Validate the file name to prevent directory traversal attacks
    const safeFileName = path.basename(fileName);

    const filePath = path.join(staticDir, safeFileName);

    // Check if the file exists
    fs.access(filePath, fs.constants.F_OK, (err) => {
        if (err) {
            return res.status(404).send('File not found');
        }

        // Send the file as an attachment
        res.download(filePath, (err) => {
            if (err) {
                console.error('Error sending file:', err);
                res.status(500).send('Internal Server Error');
            }
        });
    });
});

// Start the server
const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
    console.log(`Server is running on port ${PORT}`);
});
