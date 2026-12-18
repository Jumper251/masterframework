// Import required libraries
const express = require('express');
const multer = require('multer');
const fs = require('fs');
const path = require('path');
const app = express();

// Define upload folder
const uploadFolder = path.join(__dirname, 'uploads');

// Create upload middleware
const upload = multer({
  dest: uploadFolder,
  limits: {
    fileSize: 5 * 1024 * 1024 // 5MB
  },
  fileFilter(req, file, cb) {
    if (!file.originalname.endsWith('.pdf')) {
      return cb(new Error('Only PDF files are allowed!'))
    }
    cb(null, true)
  }
});

// Endpoint to handle PDF file upload
app.post('/upload', upload.single('file'), (req, res) => {
  // Check if file was uploaded successfully
  if (!req.file) {
    return res.status(400).send({ message: 'No file uploaded!' });
  }

  // Get file name and path
  const fileName = req.file.originalname;
  const filePath = req.file.path;

  // Move uploaded file to a more organized folder structure (optional)
  const newFilePath = path.join(uploadFolder, 'files', fileName);
  fs.renameSync(filePath, newFilePath);

  res.send({ message: `File uploaded successfully: ${fileName}` });
});

// Start server
const port = 3000;
app.listen(port, () => {
  console.log(`Server started on port ${port}`);
});
