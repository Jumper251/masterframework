const express = require('express');
const shortid = require('shortid');
const app = express();
const port = 3000;

// In-memory storage for demonstration purposes
const urlDatabase = {};

app.use(express.urlencoded({ extended: true }));

// Route to create a short URL
app.post('/shorten', (req, res) => {
    const originalUrl = req.body.url;
    if (!originalUrl) {
        return res.status(400).send('URL is required');
    }
    const shortCode = shortid.generate();
    urlDatabase[shortCode] = originalUrl;
    res.send(`Short URL: http://localhost:${port}/${shortCode}`);
});

// Route to redirect to the original URL
app.get('/:shortCode', (req, res) => {
    const originalUrl = urlDatabase[req.params.shortCode];
    if (originalUrl) {
        res.redirect(originalUrl);
    } else {
        res.status(404).send('URL not found');
    }
});

app.listen(port, () => {
    console.log(`Server running at http://localhost:${port}`);
});
