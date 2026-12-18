const express = require('express');
const app = express();

// Create a regular expression to match the target URL
const urlRegex = /^https?:\/\/example\.com\/(search|products)$/;
const defaultUrl = 'https://example.com/default';

app.get('/*', (req, res) => {
  // Get the target URL from the request
  const targetUrl = req.url;

  // Use the regular expression to match the target URL
  if (urlRegex.test(targetUrl)) {
    // If the target URL matches, return it as the redirect target
    res.redirect(targetUrl);
  } else {
    // If the target URL does not match, use the default URL
    res.redirect(defaultUrl);
  }
});

app.listen(3000, () => {
  console.log('Server is listening on port 3000');
});
