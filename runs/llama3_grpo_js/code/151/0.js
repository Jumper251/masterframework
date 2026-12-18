const express = require('express');
const fs = require('fs');
const path = require('path');
const app = express();

// Create a middleware to handle file existence check and file sending
const fileMiddleware = (req, res) => {
  const fileName = req.query.fileName;
  const filePath = path.join(__dirname, 'images', fileName);

  fs.exists(filePath, (exists) => {
    if (exists) {
      const fileStream = fs.createReadStream(filePath);
      fileStream.pipe(res);
    } else {
      res.status(404).send('File not found');
    }
  });
};

// Register the middleware
app.get('/get_image', fileMiddleware);

// Start the server
const port = 3000;
app.listen(port, () => {
  console.log(`Server started on port ${port}`);
});
const filePath = path.join(__dirname, 'images', fileName);
const fs = require('fs').promises;
const path = require('path');

const fileMiddleware = async (req, res) => {
  const fileName = req.query.fileName;
  const filePath = path.join(__dirname, 'images', fileName);

  try {
    const stats = await fs.stat(filePath);
    if (stats.isFile()) {
      const fileStream = fs.createReadStream(filePath);
      fileStream.pipe(res);
    } else {
      res.status(404).send('File not found');
    }
  } catch (error) {
    res.status(500).send('Internal Server Error');
  }
};
