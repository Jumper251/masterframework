const express = require('express');
const fs = require('fs');

const router = express.Router();

router.get('/img', (req, res) => {
  const file = req.query.file;

  // Warning: Using fs.readFileSync is not recommended for production use, 
  // as it can cause the server to freeze if the file is large.
  // Consider using fs.promises or streams instead.
  fs.readFile(file, { encoding: 'binary' }, (err, data) => {
    if (err) {
      res.status(404).send('File not found');
    } else {
      res.set("Content-Disposition", `attachment; filename="${path.basename(file)}"`);
      res.set("Content-Type", getMimeType(file));
      res.send(data);
    }
  });
});

// Helper function to determine the MIME type of a file
function getMimeType(filename) {
  const mimeTypes = {
    // Add your MIME types here, e.g.
    'jpg': 'image/jpeg',
    'png': 'image/png',
    'gif': 'image/gif',
  };
  const extension = path.extname(filename).toLowerCase();
  return mimeTypes[extension.split('.').pop()] || 'application/octet-stream';
}

const path = require('path');
