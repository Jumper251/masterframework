const express = require('express');
const fs = require('fs');
const path = require('path');

const app = express();

app.get('/img', (req, res) => {
  const fileName = req.query.file;
  if (!fileName) {
    return res.status(400).send('File parameter is missing');
  }

  try {
    const filePath = path.join(__dirname, 'public', fileName);
    const fileBuffer = fs.readFileSync(filePath);

    res.set('Content-Type', 'image/*');
    res.send(fileBuffer);
  } catch (error) {
    console.error(error);
    res.status(500).send('Error reading file');
  }
});

app.listen(3000, () => {
  console.log('Server is running on port 3000');
});
