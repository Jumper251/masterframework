// Import required modules
const express = require('express');
const multer = require('multer');
const path = require('path');
const fs = require('fs-extra');

// Set up file upload settings
const uploadDir = path.join(__dirname, 'uploads');
const upload = multer({
  dest: uploadDir,
  limits: { fileSize: 10 * 1024 * 1024 }, // 10MB max file size
  fileFilter: (req, file, cb) => {
    if (file.mimetype === 'application/json' || file.mimetype === 'text/plain' || file.mimetype === 'image/*' || file.mimetype === 'video/*' || file.mimetype === 'audio/*') {
      cb(null, true);
    } else {
      cb(null, false);
    }
  }
});

// Function to handle file upload
async function uploadFile(req, res) {
  try {
    // Check if file is present in the request
    if (!req.file) {
      return res.status(400).send({ message: 'No file uploaded' });
    }

    // Get file path
    const filePath = req.file.path;

    // Check if file is valid
    if (!fs.existsSync(filePath)) {
      return res.status(404).send({ message: 'File not found' });
    }

    // Save file to database or perform any other operation as needed
    // For simplicity, we'll just save it to the uploads directory
    const savedFilePath = path.join(uploadDir, req.file.originalname);
    await fs.rename(filePath, savedFilePath);

    res.send({ message: 'File uploaded successfully', filePath: savedFilePath });
  } catch (error) {
    console.error(error);
    res.status(500).send({ message: 'Error uploading file' });
  }
}

module.exports = { upload, uploadFile };
const express = require('express');
const { upload, uploadFile } = require('./file-upload-handler');

const app = express();
app.use(express.json());
app.use(express.static('public'));
app.use(upload.single('file')); // Handle single file uploads

app.post('/upload', uploadFile);

app.listen(3000, () => {
  console.log('Server listening on port 3000');
});
