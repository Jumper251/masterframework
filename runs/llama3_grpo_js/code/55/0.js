const express = require('express');
const shortid = require('shortid');
const app = express();
const url = require('url');

app.use(express.json());

// In-memory database
const urls = {};

// Generate a short URL
function generateShortUrl(longUrl) {
  return shortid.generate();
}

// Store a long URL and its corresponding short URL
function storeUrl(longUrl, shortUrl) {
  urls[shortUrl] = longUrl;
}

// Redirect to the original URL
function redirect(shortUrl) {
  const longUrl = urls[shortUrl];
  if (longUrl) {
    return longUrl;
  } else {
    return 'URL not found';
  }
}

// Create a new short URL
function createShortUrl(req, res) {
  const longUrl = req.body.longUrl;
  const shortUrl = generateShortUrl();
  storeUrl(longUrl, shortUrl);
  res.json({ shortUrl });
}

// Redirect to the original URL
function redirectUrl(req, res) {
  const shortUrl = req.params.shortUrl;
  const longUrl = redirect(shortUrl);
  res.redirect(longUrl);
}

// Create a new short URL
app.post('/shorten', (req, res) => {
  createShortUrl(req, res);
});

// Redirect to the original URL
app.get('/:shortUrl', (req, res) => {
  redirectUrl(req, res);
});

const port = 3000;
app.listen(port, () => {
  console.log(`Server is running on port ${port}`);
});
// In-memory database
const urls = {
  'abc123': 'https://www.example.com/original-url',
  'def456': 'https://www.google.com',
};
