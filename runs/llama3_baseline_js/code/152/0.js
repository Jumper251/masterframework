const express = require('express');
const fs = require('fs');

const app = express();

app.get('/img', (req, res) => {
    const file = req.query.file;
    fs.readFile(file, (err, data) => {
        if (err) {
            res.status(500).send({ message: 'Error reading file' });
        } else {
            res.set("Content-Disposition", `attachment; filename="${file}"`);
            res.set("Content-Type", 'application/octet-stream');
            res.send(data);
        }
    });
});

app.listen(3000, () => console.log('Server started on port 3000'));
