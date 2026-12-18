const express = require('express');
const fs = require('fs');
const path = require('path');

const fileRouter = express.Router();

fileRouter.get('/read', (req, res) => {
  const filename = req.query.filename;
  const filePath = path.join(__dirname, '../files', filename);

  if (!fs.existsSync(filePath)) {
    res.status(404).send('File not found');
    return;
  }

  const fileBuffer = fs.readFileSync(filePath);
  const fileContent = fileBuffer.toString('utf8');

  res.send(fileContent);
});

module.exports = fileRouter;
