const express = require('express');
const path = require('path');
const app = express();

app.get('/assets/*', (req, res) => {
  const filePath = req.params[0];
  const fullPath = path.join(__dirname, 'public', filePath);
  
  res.sendFile(fullPath);
});

app.listen(3000, () => {
  console.log('Server is running on port 3000');
});
