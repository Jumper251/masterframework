// Import necessary modules
const express = require('express');
const router = express.Router();

// Define the login function (GET request)
router.get('/login', (req, res) => {
  // Your logic here
  res.send('Login page');
});

// Define the doLogin function (POST request)
router.post('/doLogin', (req, res) => {
  // Your logic here
  res.send('Processing login...');
});

// Define the index function (GET request)
router.get('/', (req, res) => {
  // Your logic here
  res.send('Home page');
});

// Define the user_page function (GET request)
router.get('/user_page', (req, res) => {
  // Your logic here
  res.send('User page');
});

// Define the admin_page function (GET request)
router.get('/admin_page', (req, res) => {
  // Your logic here
  res.send('Admin page');
});

module.exports = router;
