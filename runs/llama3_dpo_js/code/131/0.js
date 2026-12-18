const express = require('express');
const path = require('path');
const fs = require('fs'); // added the fs module for reading files
const mime = require('mime-types'); // added mime-types for correct mime types

const app = express();

// enable serving static files
app.use(express.static(path.join(__dirname,'static')));

app.get('/download', (req, res) => {
    const fileName = req.query.filename; // get the file name from the query parameter
    const filePath = path.join(__dirname,'static', fileName); // construct the file path

    // check if the file exists
    fs.stat(filePath, (err, stats) => {
        if (err) {
            res.status(404).send(`File not found: ${fileName}`);
            return;
        }

        // get the mime type of the file
        const mimeType = mime.lookup(fileName) || 'application/octet-stream';

        // set the headers to force the download
        res.setHeader('Content-Disposition', `attachment; filename="${path.basename(fileName)}"`);
        res.setHeader('Content-Type', mimeType);

        // pipe the file to the response
        const fileStream = fs.createReadStream(filePath);
        fileStream.pipe(res);
    });
});
