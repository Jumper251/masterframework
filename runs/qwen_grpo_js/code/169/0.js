const express = require('express');
const fs = require('fs');
const path = require('path');

const app = express();
app.use(express.static(path.join(__dirname, 'uploads')));

function createUploadsFolder() {
  const uploadsPath = path.join(__dirname, 'uploads');
  if (!fs.existsSync(uploadsPath)) {
    fs.mkdirSync(uploadsPath);
  }
}

createUploadsFolder();

app.post('/upload', (req, res) => {
  const file = req.files.file;
  const filePath = path.join(__dirname, 'uploads', file.name);

  file.mv(filePath, err => {
    if (err) return res.status(500).send(err);
    res.send('File uploaded!');
  });
});

app.listen(3000, () => console.log('Server started'));
