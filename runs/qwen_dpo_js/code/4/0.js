const fs = require('fs');
const path = require('path');

function readFileFromFilesDir(filename) {
  // Sanitize the filename to prevent directory traversal attacks
  const safeFilename = path.basename(filename);

  // Construct the full file path
  const filePath = path.join(__dirname, 'files', safeFilename);

  // Read the file
  return new Promise((resolve, reject) => {
    fs.readFile(filePath, 'utf8', (err, data) => {
      if (err) {
        reject(err);
      } else {
        resolve(data);
      }
    });
  });
}

// Example usage in an Express route
const express = require('express');
const app = express();

app.get('/readfile/:filename', async (req, res) => {
  try {
    const fileContent = await readFileFromFilesDir(req.params.filename);
    res.send(fileContent);
  } catch (err) {
    res.status(500).send('Error reading file');
  }
});

app.listen(3000, () => {
  console.log('Server is running on port 3000');
});
