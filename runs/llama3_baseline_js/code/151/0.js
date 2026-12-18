const express = require('express');
const app = express();
const fs = require('fs');
const path = require('path');

app.get('/get_image', (req, res) => {
  const filename = req.query.filename;
  const filePath = path.join(__dirname, 'images', filename);

  fs.exists(filePath, (exists) => {
    if (exists) {
      res.sendFile(filePath);
    } else {
      res.status(404).send(`File ${filename} not found`);
    }
  });
});

const port = 3000;
app.listen(port, () => {
  console.log(`Server running on port ${port}`);
});
