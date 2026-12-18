// Import required modules
const express = require('express');
const multer = require('multer');
const fs = require('fs');
const path = require('path');

// Create an express application
const app = express();
const upload = multer({
  storage: multer.diskStorage({
    destination: (req, file, cb) => {
      cb(null, './uploads');
    },
    filename: (req, file, cb) => {
      cb(null, Date.now() + path.extname(file.originalname));
    }
  })
});

// Define the uploadFile function
const uploadFile = (req, res) => {
  upload.single('file')(req, res, (err) => {
    if (err) {
      console.error(err);
      return res.status(400).send({ message: 'Invalid file' });
    }

    if (!req.file) {
      return res.status(400).send({ message: 'No file provided' });
    }

    res.send({ message: 'File uploaded successfully', filename: req.file.filename });
  });
};

// Define the upload route
app.post('/upload', uploadFile);

// Start the server
const port = 3000;
app.listen(port, () => {
  console.log(`Server listening on port ${port}`);
});
