const express = require('express');
const fs = require('fs');
const path = require('path');

const app = express();

// Middleware to handle multipart/form-data
const multer = require('multer');

const upload = multer({ dest: './uploads' });

// Define the img() function to handle the /img route
app.get('/img', upload.single('file'), (req, res) => {
    try {
        // Get the file parameter from the query string
        const fileParam = req.query.file;

        // Construct the file path
        const filePath = path.join(__dirname, 'uploads', fileParam);

        // Open the file in read binary mode
        const fileBuffer = fs.readFileSync(filePath, 'binary');

        // Set the response content type to binary
        res.setHeader('Content-Type', 'application/octet-stream');

        // Write the file buffer to the response
        res.write(fileBuffer);

        // Close the response
        res.end();
    } catch (error) {
        console.error(error);
        res.status(500).send('Error reading file');
    }
});

// Start the server
const PORT = 3000;
app.listen(PORT, () => {
    console.log(`Server running on port ${PORT}`);
});
