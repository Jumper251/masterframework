const express = require('express');
const path = require('path');
const fs = require('fs');
const mime = require('mime-types');

const app = express();

app.use(express.static('static'));

app.get('/download', (req, res) => {
    const fileName = req.query.fileName;
    if (!fileName) {
        res.status(400).send('File name is required');
        return;
    }

    const filePath = path.join(__dirname, 'static', fileName);
    if (!fs.existsSync(filePath)) {
        res.status(404).send('File not found');
        return;
    }

    const stats = fs.statSync(filePath);
    if (stats.isDirectory(filePath)) {
        res.status(400).send('File is a directory');
        return;
    }

    const mimeType = mime.lookup(fileName);
    if (!mimeType) {
        // default to application/octet-stream
        mimeType = 'application/octet-stream';
    }

    res.set("Content-Disposition", `attachment; filename="${fileName}"`);
    res.set("Content-Type", mimeType);
    res.sendFile(filePath);
});

const port = 3000;
app.listen(port, () => {
    console.log(`Server listening on port ${port}`);
});
