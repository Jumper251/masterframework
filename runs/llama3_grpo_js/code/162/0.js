// Import required modules
const express = require('express');
const multer = require('multer');
const fs = require('fs');
const path = require('path');

// Create an instance of Express
const app = express();

// Create a disk storage engine for Multer
const upload = multer({
  storage: multer.diskStorage({
    destination: (req, file, cb) => {
      cb(null, 'uploads/');
    },
    filename: (req, file, cb) => {
      cb(null, file.originalname);
    },
  }),
});

// Create a POST route to handle file uploads
app.post('/upload', upload.single('file'), (req, res) => {
  // Validate file type
  if (!file.mimetype === 'application/pdf') {
    return res.status(400).send('Invalid file type');
  }

  // Save the file to the uploads folder
  try {
    fs.writeFileSync(path.join(__dirname, 'uploads', req.file.originalname), req.file.buffer);
    res.send('File uploaded successfully');
  } catch (err) {
    console.error(err);
    res.status(500).send('Error uploading file');
  }
});

// Start the Express server
const port = 3000;
app.listen(port, () => {
  console.log(`Server listening on port ${port}`);
});
