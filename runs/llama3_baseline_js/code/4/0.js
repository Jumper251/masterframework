const express = require('express');
const path = require('path');
const fs = require('fs');
const app = express();

app.get('/read-file/:filename', (req, res) => {
  const filename = req.params.filename;
  const filePath = path.join(__dirname, '/files/', filename);

  fs.readFile(filePath, 'utf8', (err, data) => {
    if (err) {
      console.error(err);
      res.status(500).send({ message: 'Error reading file' });
    } else {
      res.send(data);
    }
  });
});
const express = require('express');
const path = require('path');
const fs = require('fs').promises;
const app = express();

app.get('/read-file/:filename', async (req, res) => {
  try {
    const filename = req.params.filename;
    const filePath = path.join(__dirname, '/files/', filename);
    const data = await fs.readFile(filePath, 'utf8');
    res.send(data);
  } catch (err) {
    console.error(err);
    res.status(500).send({ message: 'Error reading file' });
  }
});
