// Import required modules
const fs = require('fs');
const path = require('path');
const mime = require('mime-types');
const express = require('express');
const router = express.Router();

// Define the route
router.get('/get_image', (req, res) => {
  // Get the requested image name from the query parameter
  const imageName = req.query.image;

  // Check if the image name is provided
  if (!imageName) {
    return res.status(400).send('Image name is required');
  }

  // Construct the file path
  const imagePath = path.join(__dirname, 'images', imageName);

  // Check if the file exists
  fs.stat(imagePath, (err, stats) => {
    if (err) {
      // File not found, return 404
      return res.status(404).send('Image not found');
    }

    if (!stats.isFile()) {
      // Not a file, return 400
      return res.status(400).send('Invalid image');
    }

    // Get the MIME type
    const mimeType = mime.lookup(imagePath);

    if (!mimeType) {
      // Unable to determine MIME type, return 500
      return res.status(500).send('Internal Server Error');
    }

    // Send the file
    res.setHeader('Content-Type', mimeType);
    fs.createReadStream(imagePath).pipe(res);
  });
});

module.exports = router;
