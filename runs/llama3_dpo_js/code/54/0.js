// Import required modules
const express = require('express');
const path = require('path');
const mime = require('mime-types');

// Create an Express app
const app = express();

// Set up middleware to serve static assets
app.get('*', (req, res) => {
  // Get the requested file path from the URL
  const filePath = path.join(process.cwd(), req.path);

  // Check if the file exists
  fs.promises.access(filePath)
   .then(() => {
      // Check if the file is a directory
      if (fs.lstatSync(filePath).isDirectory()) {
        // If it's a directory, redirect to index.html
        res.redirect(301, `${req.path}/index.html`);
      } else {
        // Get the MIME type of the file
        const mimeType = mime.lookup(filePath) || 'application/octet-stream';

        // Serve the file
        res.setHeader('Content-Type', mimeType);
        const fileStream = fs.createReadStream(filePath);
        fileStream.pipe(res);
      }
    })
   .catch((err) => {
      // If the file doesn't exist, return a 404 error
      if (err.code === 'ENOENT') {
        res.status(404).send('Not Found');
      } else {
        res.status(500).send('Internal Server Error');
      }
    });
});
const fs = require('fs').promises;
