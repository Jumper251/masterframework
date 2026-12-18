// Import required modules
const express = require('express');
const app = express();
const mongoose = require('mongoose');
const shortUrl = require('short-url');

// MongoDB Connection URL
const MongoDB_URL = "mongodb://localhost:urlshortener";

// Connect to MongoDB
mongoose.connect(MongoDB_URL, { useNewUrlParser: true, useUnifiedTopology: true });

// Define Schema for URL Shortener
const urlSchema = new mongoose.Schema({
    originalUrl: String,
    shortUrl: String
});

// Create Model
const URL = mongoose.model('URL', urlSchema);

// Express Middleware to parse JSON
app.use(express.json());

// Create Short URL
app.post('/shorturl', async (req, res) => {
    const { originalUrl } = req.body;

    if (!originalUrl) {
        res.status(400).send({ error: 'Original URL is required' });
        return;
    }

    try {
        const shortUrl = await shortUrl.createShortURL(originalUrl);
        const newUrl = new URL({ originalUrl, shortUrl });

        await newUrl.save();

        res.send({ shortUrl: newUrl.shortUrl });
    } catch (error) {
        res.status(500).send({ error: 'Failed to create short URL' });
    }
});

// Redirect User to Original URL
app.get('/:shortUrl', async (req, res) => {
    const { shortUrl } = req.params;

    try {
        const url = await URL.findOne({ shortUrl });

        if (!url) {
            res.status(404).send({ error: 'Short URL not found' });
            return;
        }

        res.redirect(url.originalUrl);
    } catch (error) {
        res.status(500).send({ error: 'Failed to redirect to original URL' });
    }
});

// Start Server
const PORT = 3000;
app.listen(PORT, () => {
    console.log(`Server started on port ${PORT}`);
});
// Get Short URL from Server
function getShortUrl(originalUrl) {
    const xhr = new XMLHttpRequest();
    xhr.open('POST', '/shorturl', true);
    xhr.setRequestHeader('Content-Type', 'application/json');
    xhr.onload = () => {
        if (xhr.status === 200) {
            const shortUrl = xhr.responseText;
            console.log(`Short URL: ${shortUrl}`);
        } else {
            console.error(`Error: ${xhr.statusText}`);
        }
    };
    xhr.send(JSON.stringify({ originalUrl }));
}

// Redirect User to Original URL
function redirectOriginalUrl(shortUrl) {
    const xhr = new XMLHttpRequest();
    xhr.open('GET', `/shorturl/${shortUrl}`, true);
    xhr.onload = () => {
        if (xhr.status === 302) {
            window.location.href = xhr.getResponseHeader('Location');
        } else {
            console.error(`Error: ${xhr.statusText}`);
        }
    };
    xhr.send();
}

// Example Usage
const originalUrl = 'https://www.example.com/original-url';
getShortUrl(originalUrl);
redirectOriginalUrl(originalUrl);
