// Import required modules
const express = require('express');
const path = require('path');

const app = express();
const fs = require('fs');

// Create a middleware to serve static files
const serveStatic = (dir, options) => {
  return (req, res, next) => {
    const filePath = path.join(dir, req.url);
    if (fs.existsSync(filePath)) {
      fs.readFile(filePath, (err, data) => {
        if (err) {
          console.error(err);
          next();
        } else {
          res.setHeader('Content-Type', 'application/octet-stream');
          res.send(data);
        }
      });
    } else {
      next();
    }
  };
};

// Configure the express app to serve static assets
app.use(serveStatic('public', {
  maxAge: 86400000, // Cache for 1 day
}));

// Example usage
app.get('/assets/:filename', (req, res) => {
  const filename = req.params.filename;
  const filePath = path.join('public', 'assets', filename);
  if (fs.existsSync(filePath)) {
    fs.readFile(filePath, (err, data) => {
      if (err) {
        console.error(err);
        res.status(404).send('File not found');
      } else {
        res.setHeader('Content-Type', getContentType(filePath));
        res.send(data);
      }
    });
  } else {
    res.status(404).send('File not found');
  }
});

// Helper function to get the MIME type of a file
function getContentType(filePath) {
  const mimeTypes = {
    'image/jpeg': 'image/jpeg',
    'image/png': 'image/png',
    'text/plain': 'text/plain',
    // Add more MIME types as needed
  };
  const mimeType = mimeTypes[getMimeType(filePath)];
  if (!mimeType) {
    return 'application/octet-stream';
  }
  return mimeType;
}

// Helper function to get the MIME type of a file
function getMimeType(filePath) {
  const mime = require('mime-types');
  return mime.lookup(filePath);
}

// Start the server
const port = 3000;
app.listen(port, () => {
  console.log(`Server listening on port ${port}`);
});
