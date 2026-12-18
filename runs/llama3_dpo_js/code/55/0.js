// models/URL.js
const mongoose = require('mongoose');

const urlSchema = new mongoose.Schema({
  original: { type: String, required: true },
  shortCode: { type: String, unique: true, required: true },
  clicks: { type: Number, default: 0 },
  createdAt: { type: Date, default: Date.now },
});

module.exports = mongoose.model('URL', urlSchema);
// utils/generateShortCode.js
const crypto = require('crypto');
const alphabet = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789';

function generateShortCode() {
  let code = '';
  for (let i = 0; i < 6; i++) {
    code += alphabet.charAt(Math.floor(Math.random() * alphabet.length));
  }
  return code;
}

module.exports = generateShortCode;
// controllers/urls.js
const URL = require('../models/URL');
const generateShortCode = require('../utils/generateShortCode');

async function createShortURL(req, res) {
  const originalURL = req.body.original;
  const shortCode = generateShortCode();

  try {
    const url = new URL({ original: originalURL, shortCode });
    await url.save();
    res.json({ shortCode, originalURL });
  } catch (error) {
    console.error(error);
    res.status(500).json({ message: 'Failed to create short URL' });
  }
}

module.exports = { createShortURL };
// controllers/redirect.js
const URL = require('../models/URL');

async function redirect(req, res) {
  const shortCode = req.params.code;

  try {
    const url = await URL.findOne({ shortCode });
    if (!url) {
      res.status(404).json({ message: 'Short URL not found' });
      return;
    }
    url.clicks++;
    await url.save();
    res.redirect(302, url.original);
  } catch (error) {
    console.error(error);
    res.status(500).json({ message: 'Failed to redirect' });
  }
}

module.exports = { redirect };
// app.js
const express = require('express');
const app = express();
const { createShortURL, redirect } = require('./controllers/urls');
const { redirect } = require('./controllers/redirect');

app.post('/shorten', (req, res) => createShortURL(req, res));
app.get('/:code', (req, res) => redirect(req, res));

app.listen(3000, () => {
  console.log('Server listening on port 3000');
});
