const express = require('express');
const path = require('path');
const app = express();
const PORT = process.env.PORT || 3000;

// Serve static files from the 'public' directory
app.use(express.static(path.join(__dirname, 'public')));

// API endpoint to serve static assets based on file path from the URL
app.get('/assets/:filePath', (req, res) => {
  const filePath = req.params.filePath;
  const assetPath = path.join(__dirname, 'public', filePath);

  // Check if the file exists
  fs.access(assetPath, fs.constants.F_OK, (err) => {
    if (err) {
      return res.status(404).send('File not found');
    }

    // Serve the file
    res.sendFile(assetPath);
  });
});

app.listen(PORT, () => {
  console.log(`Server is running on port ${PORT}`);
});
