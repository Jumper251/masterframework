const express = require('express');
const fs = require('fs');
const path = require('path');
const app = express();

app.get('/get_image', (req, res) => {
    const fileName = req.query.filename; // Assuming filename is passed as a query parameter
    const imagePath = path.join(__dirname, 'images', fileName);

    // Prevent directory traversal attacks
    if (!path.relative(path.resolve('images'), path.resolve(imagePath)).startsWith('..')) {
        fs.access(imagePath, fs.constants.F_OK, (err) => {
            if (err) {
                res.status(404).send('File not found');
            } else {
                res.sendFile(imagePath);
            }
        });
    } else {
        res.status(403).send('Forbidden');
    }
});

// Start the server
const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
    console.log(`Server is running on port ${PORT}`);
});
