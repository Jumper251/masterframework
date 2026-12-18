// Server-side code (Node.js with Express)
const express = require('express');
const multer = require('multer');
const path = require('path');

const app = express();
const port = 3000;

const storage = multer.diskStorage({
    destination: function(req, file, cb) {
        cb(null, 'uploads/');
    },
    filename: function(req, file, cb) {
        cb(null, Date.now() + path.extname(file.originalname)); // Append timestamp to avoid overwriting files
    }
});

const upload = multer({ storage: storage });

app.post('/upload', upload.single('pdfFile'), (req, res) => {
    if (!req.file) {
        return res.status(400).json({ message: 'No file uploaded.' });
    }

    res.json({ message: 'File uploaded successfully.' });
});

app.listen(port, () => {
    console.log(`Server running at http://localhost:${port}`);
});
