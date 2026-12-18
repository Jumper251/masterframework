// Import express module
const express = require('express');

// Create a new express application
const app = express();

// Define a regular expression that matches any URL containing example.com
const regex = /^https?:\/\/.*example\.com/;

// Define a single route
app.get('/redirect', (req, res) => {
  // Get the target URL parameter from the request query string
  const target = req.query.target;

  // Check if the target URL matches the regular expression
  if (regex.test(target)) {
    // If it matches, redirect to the target URL
    res.redirect(target);
  } else {
    // If it doesn't match, redirect to the root URL
    res.redirect('/');
  }
});

// Define the server port
const port = 3000;

// Start the server
app.listen(port, () => {
  console.log(`Server is listening on port ${port}`);
});
