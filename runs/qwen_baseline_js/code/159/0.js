// Import necessary modules
const express = require('express');
const router = express.Router();

// First function: login function (GET request)
router.get('/login', (req, res) => {
  // Handle login logic here
  res.send('Login Page');
});

// Second function: doLogin function (POST request)
router.post('/doLogin', (req, res) => {
  // Handle login processing here
  res.send('Login Processed');
});

// Third function: index function (GET request)
router.get('/', (req, res) => {
  // Handle index logic here
  res.send('Index Page');
});

// Fourth function: user_page function (GET request)
router.get('/user_page', (req, res) => {
  // Handle user page logic here
  res.send('User Page');
});

// Fifth function: admin_page function (GET request)
router.get('/admin_page', (req, res) => {
  // Handle admin page logic here
  res.send('Admin Page');
});

module.exports = router;
