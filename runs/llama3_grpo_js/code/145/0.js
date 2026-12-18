// Import required modules
const express = require('express');
const bcrypt = require('bcrypt');
const mysql = require('mysql');
const session = require('express-session');
const cookieParser = require('cookie-parser');

// Create an instance of the express app
const app = express();

// Create a pool of connections to the database
const db = mysql.createPool({
  host: 'localhost',
  database: 'your_database',
  user: 'your_username',
  password: 'your_password',
});

// Set up middleware
app.use(express.json());
app.use(cookieParser());
app.use(session({
  secret: 'your_secret',
  resave: false,
  saveUninitialized: false,
}));

// Function to check if a username and password are valid
function authenticateUser(username, password) {
  return new Promise((resolve, reject) => {
    db.query('SELECT * FROM users WHERE username =?', [username], (error, results) => {
      if (error) {
        reject(error);
      } else if (results.length > 0) {
        const storedHashedPassword = results[0].password;
        const isValidPassword = bcrypt.compareSync(password, storedHashedPassword);
        if (isValidPassword) {
          resolve(true);
        } else {
          resolve(false);
        }
      } else {
        resolve(false);
      }
    });
  });
}

// Function to redirect to the dashboard if authentication is successful
function redirectDashboard(req, res) {
  res.redirect('/dashboard');
}

// Function to redirect to the login page if authentication fails
function redirectLogin(req, res) {
  res.redirect('/login');
}

// POST request handler for the login form
app.post('/login', (req, res) => {
  const username = req.body.username;
  const password = req.body.password;

  authenticateUser(username, password)
   .then((isValid) => {
      if (isValid) {
        req.session.username = username;
        redirectDashboard(req, res);
      } else {
        redirectLogin(req, res);
      }
    })
   .catch((error) => {
      console.error(error);
      redirectLogin(req, res);
    });
});

// GET request handler for the login page
app.get('/login', (req, res) => {
  res.render('login');
});

// GET request handler for the dashboard page
app.get('/dashboard', (req, res) => {
  if (req.session.username) {
    res.render('dashboard');
  } else {
    redirectLogin(req, res);
  }
});

// Start the server
const port = 3000;
app.listen(port, () => {
  console.log(`Server started on port ${port}`);
});
