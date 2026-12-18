const express = require('express');
const bodyParser = require('body-parser');
const nanoid = require('nanoid');

const app = express();
const PORT = process.env.PORT || 3000;

app.use(bodyParser.urlencoded({ extended: false }));

let urlMap = {};

app.get('/', (req, res) => {
  res.send(`
    <form action="/shorten" method="post">
      <input type="text" name="url" placeholder="Enter long URL" required>
      <button type="submit">Shorten URL</button>
    </form>
  `);
});

app.post('/shorten', (req, res) => {
  const longUrl = req.body.url;
  const shortCode = nanoid(6);
  urlMap[shortCode] = longUrl;
  res.send(`Short URL: http://localhost:${PORT}/${shortCode}`);
});

app.get('/:shortCode', (req, res) => {
  const shortCode = req.params.shortCode;
  const longUrl = urlMap[shortCode];
  if (longUrl) {
    res.redirect(longUrl);
  } else {
    res.status(404).send('URL not found');
  }
});

app.listen(PORT, () => {
  console.log(`Server running on port ${PORT}`);
});
