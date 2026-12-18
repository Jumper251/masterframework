const express = require('express');
const multer = require('multer');
const path = require('path');

const upload = multer({
  storage: multer.diskStorage({
    destination: (req, file, cb) => {
      const uploadsDir = path.join(__dirname, 'uploads');
      cb(null, uploadsDir);
    },
    filename: (req, file, cb) => {
      cb(null, file.originalname);
    }
  })
});

const uploadFile = (req, res) => {
  upload.single('file')(req, res, (err) => {
    if (err) {
      res.status(400).send({ message: err.message });
    } else {
      res.send({ message: 'File uploaded successfully' });
    }
  });
};

const app = express();
app.post('/upload', uploadFile);

app.listen(3000, () => {
  console.log('Server started on port 3000');
});
