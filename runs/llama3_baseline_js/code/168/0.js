// Import required modules
const express = require('express');
const multer = require('multer');
const path = require('path');
const fs = require('fs');

// Create an Express app
const app = express();

// Middleware to parse JSON bodies
app.use(express.json());

// Middleware to parse multipart/form-data (for file uploads)
const upload = multer({
  dest: './uploads/', // upload directory
  limits: { fileSize: 1000000 }, // 1MB file size limit
});

// Route for file upload
app.post('/upload', upload.single('file'), (req, res) => {
  try {
    // Get the uploaded file path
    const filePath = req.file.path;

    // Save the file to the server
    fs.renameSync(filePath, path.join(__dirname, 'uploads', req.file.originalname));

    // Send a success response
    res.json({ message: 'File uploaded successfully' });
  } catch (err) {
    // Handle upload errors
    console.error(err);
    res.status(500).json({ message: 'Error uploading file' });
  }
});

// Start the server
const port = 3000;
app.listen(port, () => {
  console.log(`Server listening on port ${port}`);
});
