const express = require('express');
const fs = require('fs');
const path = require('path');
const app = express();

app.get('/img', (req, res) => {
  const filePath = path.join(__dirname, 'images', req.query.file);
  
  // Basic security check to prevent directory traversal attacks
  if (!filePath.startsWith(path.join(__dirname, 'images'))) {
    return res.status(403).send('Forbidden');
  }

  try {
    const fileContent = fs.readFileSync(filePath, null);
    res.send(fileContent);
  } catch (err) {
    res.status(404).send('File not found');
  }
});

app.listen(3000, () => {
  console.log('Server is running on port 3000');
});
