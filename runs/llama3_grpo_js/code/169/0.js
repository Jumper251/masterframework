const express = require('express');
const multer = require('multer');
const path = require('path');
const fs = require('fs');

const upload = multer({ dest: 'uploads/' });

const router = express.Router();

// Create a new file path for the uploaded file
const filePath = path.join(__dirname, '..', 'uploads');

// Create the uploads directory if it does not exist
if (!fs.existsSync(filePath)) {
  fs.mkdirSync(filePath, { recursive: true });
}

router.post('/upload', upload.single('file'), (req, res) => {
  try {
    // Get the uploaded file
    const file = req.file;

    // Check if the file was uploaded successfully
    if (!file) {
      return res.status(400).json({ message: 'No file uploaded' });
    }

    // Get the file extension
    const fileExt = path.extname(file.originalname);

    // Generate a new file name
    const newFileName = `file-${Date.now()}${fileExt}`;

    // Create a new file in the uploads directory
    const newFile = path.join(filePath, newFileName);
    fs.copyFileSync(file.path, newFile);

    // Delete the original file
    fs.unlinkSync(file.path);

    // Return a success response
    return res.status(201).json({ message: 'File uploaded successfully', fileName: newFileName });
  } catch (error) {
    // Return an error response
    return res.status(500).json({ message: 'Error uploading file' });
  }
});

module.exports = router;
