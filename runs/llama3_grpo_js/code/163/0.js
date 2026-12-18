const express = require('express');
const multer = require('multer');
const fs = require('fs');
const path = require('path');

const app = express();
const upload = multer({ dest: 'uploads/' });

app.post('/upload', upload.single('file'), (req, res) => {
  try {
    if (req.file) {
      res.json({ message: 'File uploaded successfully', filename: req.file.filename });
    } else {
      res.status(400).json({ message: 'No file provided' });
    }
  } catch (error) {
    console.error(error);
    res.status(500).json({ message: 'Internal server error' });
  }
});

// Remove the uploaded file after a certain amount of time
const removeFile = (filename) => {
  setTimeout(() => {
    try {
      fs.unlinkSync(path.join(__dirname, 'uploads', filename));
    } catch (error) {
      console.error(error);
    }
  }, 24 * 60 * 60 * 1000); // 24 hours
};

// Remove all files in the uploads folder after a certain amount of time
const cleanUp = () => {
  setTimeout(() => {
    try {
      const files = fs.readdirSync('uploads');
      files.forEach((file) => {
        fs.unlinkSync(path.join(__dirname, 'uploads', file));
      });
    } catch (error) {
      console.error(error);
    }
  }, 24 * 60 * 60 * 1000); // 24 hours
};

// Run clean up every 24 hours
setInterval(cleanUp, 24 * 60 * 60 * 1000);

// Use a secure storage engine
const storage = multer.diskStorage({
  destination: (req, file, cb) => {
    cb(null, 'uploads');
  },
  filename: (req, file, cb) => {
    cb(null, file.originalname);
  },
});
