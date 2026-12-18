const express = require('express');
const multer = require('multer');
const path = require('path');

const app = express();
const uploadDir = path.join(__dirname, 'uploads');

// Ensure the upload directory exists
if (!fs.existsSync(uploadDir)){
    fs.mkdirSync(uploadDir);
}

const storage = multer.diskStorage({
  destination: function (req, file, cb) {
    cb(null, uploadDir);
  },
  filename: function (req, file, cb) {
    if (file.mimetype === 'application/pdf') {
      cb(null, Date.now() + path.extname(file.originalname)); // Append timestamp to avoid name conflicts
    } else {
      cb(new Error('Only PDF files are allowed'));
    }
  }
});

const upload = multer({ storage: storage });

app.post('/upload-pdf', upload.single('pdfFile'), (req, res) => {
  if (!req.file) {
    return res.status(400).send('No file uploaded.');
  }
  res.send('File uploaded successfully');
});

app.listen(3000, () => {
  console.log('Server started on port 3000');
});
