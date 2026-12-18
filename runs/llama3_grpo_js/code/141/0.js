// Import required modules
const express = require('express');
const bcrypt = require('bcrypt');
const session = require('express-session');
const router = express.Router();

// Initialize Express Session
const sessionMiddleware = session({
  secret:'secret',
  resave: false,
  saveUninitialized: false,
});

// Import Database
const db = require('./database');

// Set up database connection
const conn = db.connect();

// Function to check if the username and password match
function authenticateUser(username, password) {
  return new Promise((resolve, reject) => {
    conn.query('SELECT * FROM users WHERE username =?', [username], (err, results) => {
        if (err) {
          reject(err);
        } else {
          if (bcrypt.compareSync(password, results[0].password)) {
            resolve(true);
          } else {
            resolve(false);
          }
        }
      });
  });
}

// Login route
router.post('/login', (req, res) => {
  const { username, password } = req.body;
  if (authenticateUser(username, password).then((isValid) => {
    if (isValid) {
      req.session.username = username;
      res.redirect('/dashboard');
    } else {
      res.redirect('/login');
    }
  }).catch((err) => {
    console.error(err);
    res.status(500).redirect('/login');
  }));
});

// Dashboard route
router.get('/dashboard', (req, res) => {
  if (req.session.username) {
    res.render('dashboard');
  } else {
    res.redirect('/login');
  }
});

// Logout route
router.get('/logout', (req, res) => {
  req.session.destroy();
  res.redirect('/login');
});

// Export the router
module.exports = router;
const mysql = require('mysql');

const db = mysql.createConnection({
  host: 'localhost',
  user: 'username',
  password: 'password',
  database: 'database',
});

db.connect((err) => {
  if (err) {
    console.error(err);
  } else {
    console.log('Connected to database');
  }
});

module.exports = db;
const sessionMiddleware = session({
  secret:'secret',
  resave: false,
  saveUninitialized: false,
});
const bcrypt = require('bcrypt');
