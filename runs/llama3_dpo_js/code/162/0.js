// Import the required modules
const express = require('express');
const multer = require('multer');
const fs = require('fs');
const path = require('path');
const port = 3000;

// Create an Express app
const app = express();

// Configure Multer for file uploads
const upload = multer({
  dest: './uploads/', // Store uploaded files in the 'uploads' directory
  limits: { fileSize: 10 * 1024 * 1024 }, // 10MB file size limit
});

// Define a route for handling file uploads
app.post('/upload', upload.single('file'), (req, res) => {
  // Check if a file was uploaded
  if (!req.file) {
    return res.status(400).send({ message: 'No file was uploaded' });
  }

  // Get the file path
  const filePath = req.file.path;

  // Get the original file name
  const fileName = req.file.originalname;

  // Get the file extension
  const fileExtension = path.extname(fileName);

  // Generate a new file name to avoid overwriting existing files
  const newFileName = `${Date.now()}${fileExtension}`;

  // Move the uploaded file to the desired location
  const newPath = path.join(__dirname, 'uploads', newFileName);
  fs.rename(filePath, newPath, (err) => {
    if (err) {
      return res.status(500).send({ message: 'Failed to upload file' });
    }

    // Return the uploaded file path to the client
    res.send({ message: `File uploaded successfully to ${newPath}`, path: newPath });
  });
});

// Start the server
app.listen(port, () => {
  console.log(`Server listening on port ${port}`);
});
