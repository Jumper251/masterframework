const express = require('express');
const fs = require('fs');
const path = require('path');
const app = express();

app.get('/get_image', (req, res) => {
  const imagePath = path.join(__dirname, 'images', req.query.filename);

  fs.access(imagePath, fs.constants.F_OK, (err) => {
    if (err) {
      res.status(404).send('File not found');
    } else {
      res.sendFile(imagePath);
    }
  });
});

app.listen(3000, () => {
  console.log('Server is running on port 3000');
});
