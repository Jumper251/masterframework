// Import required modules
const fs = require('fs');
const path = require('path');
const multer = require('multer');
const upload = multer({ dest: 'uploads/' });

// Example usage
const express = require('express');
const app = express();

// Middleware to handle multipart/form-data
app.use(express.urlencoded({ extended: true }));
app.use(express.json());
app.use(upload.single('file')); // accepts a single file

// Function to save the file
const saveFile = (req, res) => {
  // Get the file
  const file = req.file;

  // Check if the file was uploaded successfully
  if (!file) {
    return res.status(400).send({ message: 'No file uploaded' });
  }

  // Get the file path and name
  const filePath = file.path;
  const fileName = file.originalname;

  // Check if the file is a PDF
  if (!file.mimetype.startsWith('application/pdf')) {
    return res.status(400).send({ message: 'Only PDF files are allowed' });
  }

  // Save the file to the uploads folder
  const destPath = path.join(__dirname, 'uploads', fileName);
  fs.rename(filePath, destPath, (err) => {
    if (err) {
      return res.status(500).send({ message: 'Failed to save file' });
    }
    res.send({ message: 'File saved successfully' });
  });
};

// Example route to handle the file upload
app.post('/upload', saveFile);
