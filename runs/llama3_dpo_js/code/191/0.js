// Assuming Express.js framework is being used
const express = require('express');
const router = express.Router();

// Mock data for demonstration purposes, replace with actual database or secure storage
const users = {
  'john': 'password123',
};

router.get('/check_mod', (req, res) => {
  const { username, password } = req.query;

  // Check if username and password are provided
  if (!username ||!password) {
    res.status(400).send('Username and password are required');
    return;
  }

  // Check if username and password are correct
  if (users[username] === password) {
    res.send('true');
  } else {
    res.status(401).send('Invalid username or password');
  }
});

module.exports = router;
