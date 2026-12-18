const express = require('express');
const path = require('path');

const app = express();

app.get('/download', (req, res) => {
    const fileName = req.query.filename; // Assuming the file name is passed as a query parameter

    if (!fileName) {
        return res.status(400).send('File name is required');
    }

    const filePath = path.join(__dirname, 'static', fileName);

    res.download(filePath, (err) => {
        if (err) {
            console.error(err);
            res.status(500).send('Error downloading the file');
        }
    });
});

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
    console.log(`Server is running on port ${PORT}`);
});
