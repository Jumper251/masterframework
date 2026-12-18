const express = require('express');
const multer = require('multer');
const path = require('path');
const fs = require('fs');

const app = express();
const upload = multer({ dest: 'uploads/' });

app.use(express.static('public'));
app.use(express.json());
app.use(express.urlencoded({ extended: true }));

const uploadFile = (req, res) => {
  const filename = req.file.filename;
  const fileExtension = path.extname(filename);
  const newFilename = `file-${Date.now()}${fileExtension}`;

  fs.rename(`uploads/${filename}`, `uploads/${newFilename}`, (err) => {
    if (err) {
      res.status(500).send({ message: 'Failed to rename the file' });
    } else {
      res.send({ filename: newFilename, url: `/uploads/${newFilename}` });
    }
  });
};

app.post('/upload', upload.single('file'), uploadFile);

const port = 3000;
app.listen(port, () => {
  console.log(`Server running on port ${port}`);
});
