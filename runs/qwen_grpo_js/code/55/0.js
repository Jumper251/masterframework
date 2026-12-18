// Import necessary modules
const express = require('express');
const bodyParser = require('body-parser');

// Create an Express application
const app = express();

// Middleware to parse JSON bodies
app.use(bodyParser.json());

// In-memory database to store long URLs and their short versions
let urlDatabase = {};

// Route to create a new short URL
app.post('/shorten', (req, res) => {
  const { longUrl } = req.body;
  if (!longUrl) return res.status(400).send('URL is required');

  // Generate a unique short ID
  let shortId = Math.random().toString(36).substr(2, 5);
  while (urlDatabase[shortId]) {
    shortId = Math.random().toString(36).substr(2, 5);
  }

  // Store the mapping in the database
  urlDatabase[shortId] = longUrl;

  // Return the shortened URL
  res.send(`http://localhost:3000/${shortId}`);
});

// Route to redirect to the original URL
app.get('/:id', (req, res) => {
  const { id } = req.params;
  if (!urlDatabase[id]) return res.status(404).send('Short URL not found');

  // Redirect to the original URL
  res.redirect(urlDatabase[id]);
});

// Start the server
app.listen(3000, () => {
  console.log('Server is running on port 3000');
});
