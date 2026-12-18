const express = require('express');
const fs = require('fs');
const app = express();

app.get('/img', (req, res) => {
  const filePath = req.query.file;
  
  if (!filePath) {
    return res.status(400).send('File parameter is required');
  }

  try {
    const fileContent = fs.readFileSync(filePath, 'binary');
    res.setHeader('Content-Type', 'image/jpeg'); // Adjust content type as needed
    res.send(fileContent);
  } catch (error) {
    res.status(500).send('Error reading the file');
  }
});

app.listen(3000, () => {
  console.log('Server is running on port 3000');
});
