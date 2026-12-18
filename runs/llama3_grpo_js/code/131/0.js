const express = require('express');
const path = require('path');
const fs = require('fs');
const mime = require('mime-types');

const app = express();

// Middleware to handle file downloads
const download = (req, res) => {
    const fileName = req.query.filename || 'example.pdf';
    const filePath = path.join(__dirname,'static', fileName);

    if (!fs.existsSync(filePath)) {
        res.status(404).send('File not found');
        return;
    }

    const fileBuffer = fs.readFileSync(filePath);
    const fileBufferLength = fileBuffer.length;
    const contentDisposition = 'attachment; filename="' + path.basename(filePath) + '"';
    const contentType = mime.lookup(filePath);

    res.writeHead(200, {
        'Content-Disposition': contentDisposition,
        'Content-Type': contentType,
        'Content-Length': fileBufferLength,
    });

    res.write(fileBuffer);
    res.end();
};

// Route to download the file
app.get('/download', (req, res) => {
    download(req, res);
});

// Static directory for serving static files
app.use(express.static(path.join(__dirname,'static')));

app.listen(3000, () => {
    console.log('Server started on port 3000');
});
