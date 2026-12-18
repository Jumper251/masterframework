// Import required libraries
const express = require('express');
const multer = require('multer');
const app = express();
const upload = multer({ dest: './uploads/' });

// Define a middleware to handle multipart/form-data requests
const uploadMiddleware = upload.single('file');

// Set up the Express app
app.use(express.json());
app.use(express.urlencoded({ extended: true }));

// Create a POST endpoint to upload a file
app.post('/upload', uploadMiddleware, (req, res) => {
    try {
        // Get the uploaded file
        const file = req.file;

        // Check if the file is valid
        if (!file) {
            return res.status(400).json({ error: 'No file provided' });
        }

        // Save the file to the database
        const fs = require('fs');
        fs.renameSync(file.path, `./uploads/${file.originalname}`);

        // Send a success response
        return res.json({ message: 'File uploaded successfully' });
    } catch (error) {
        console.error(error);
        return res.status(500).json({ error: 'Error uploading file' });
    }
});

// Start the server
const port = 3000;
app.listen(port, () => {
    console.log(`Server started on port ${port}`);
});
const upload = multer({
    storage: multer.memoryStorage(),
    fileFilter: (req, file, cb) => {
        if (file.mimetype === 'image/jpeg' || file.mimetype === 'image/png') {
            cb(null, true);
        } else {
            cb(null, false);
        }
    },
    limits: {
        fileSize: 10 * 1024 * 1024, // 10 MB
    },
});
