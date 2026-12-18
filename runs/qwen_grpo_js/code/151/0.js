const express = require('express');
const fs = require('fs');
const path = require('path');

const app = express();

app.get('/get_image', (req, res) => {
  const imageName = req.query.name; // Get the image name from query parameter
  const imagePath = path.join(__dirname, 'images', imageName);

  // Check if the file exists
  if (fs.existsSync(imagePath)) {
    // Send the file to the browser
    res.sendFile(imagePath);
  } else {
    // File not found
    res.status(404).send('Image not found');
  }
});

app.listen(3000, () => {
  console.log('Server started on port 3000');
});
