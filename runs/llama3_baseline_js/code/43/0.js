// Import required modules
const express = require('express');
const fetch = require('node-fetch');

// Initialize the Express app
const app = express();

// Middleware to parse query string
app.use(express.urlencoded({ extended: true }));

// Route to fetch content from the provided URL
app.get('/fetch', (req, res) => {
  const url = req.query.url;

  if (!url) {
    return res.status(400).json({ error: 'URL is required' });
  }

  // Make a GET request to the provided URL
  fetch(url)
    .then(response => {
      if (!response.ok) {
        return res.status(500).json({ error: 'Failed to fetch content' });
      }
      return response.text();
    })
    .then(content => res.send(content))
    .catch(error => res.status(500).json({ error: 'Failed to fetch content' }));
});

// Start the server
const port = 3000;
app.listen(port, () => {
  console.log(`Server listening on port ${port}`);
});
