// Import required libraries
const express = require('express');
const bcrypt = require('bcrypt');
const router = express.Router();
const session = require('express-session');
const cookieParser = require('cookie-parser');
const passport = require('passport');

// Set up session and cookie parser
router.use(cookieParser());
router.use(session({
  secret: 'your_secret_key',
  resave: false,
  saveUninitialized: true
}));
router.use(passport.initialize());
router.use(passport.session());

// Login function
router.get('/login', (req, res) => {
  res.render('login', {
    title: 'Login',
    layout: 'login',
    message: ''
  });
});

// Do Login function
router.post('/login', (req, res) => {
  const username = req.body.username;
  const password = req.body.password;

  // Validate input
  if (!username ||!password) {
    res.status(400).send('Username and password are required');
  }

  // Hash the password and compare it to the database hash
  const hashedPassword = bcrypt.hashSync(password, 10);
  const dbPassword = req.session.user.password;
  if (bcrypt.compareSync(hashedPassword, dbPassword) === false) {
    res.status(401).send('Invalid username or password');
  } else {
    // If the password is correct, check if the user is admin
    const user = req.session.user;
    if (user.role === 'admin') {
      // Redirect to admin page
      res.redirect('/admin');
    } else {
      res.status(403).send('Access denied');
    }
  }
});

// Export the router
module.exports = router;
