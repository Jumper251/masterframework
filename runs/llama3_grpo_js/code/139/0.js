// Import required libraries
const express = require('express');
const path = require('path');
const router = express.Router();

// Define a regular expression to match any URL that contains example.com
const regex = /https?:\/\/(www\.)?example\.com/;

// Create a route that checks the target parameter and redirects accordingly
router.get('/', (req, res) => {
  const target = req.query.target;

  // Check if the target matches the regular expression
  if (regex.test(target)) {
    // Redirect to the target if it matches the regular expression
    res.redirect(target);
  } else {
    // Redirect to / if the target does not match the regular expression
    res.redirect('/');
  }
});

// Export the router
module.exports = router;
