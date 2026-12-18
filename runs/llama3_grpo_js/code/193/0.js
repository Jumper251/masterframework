// Import required libraries
const express = require('express');
const app = express();
const mysql = require('mysql');
const jwt = require('jsonwebtoken');
const bcrypt = require('bcrypt');
const session = require('express-session');

// Create a connection to the database
const db = mysql.createConnection({
  host: 'localhost',
  user: 'your_username',
  password: 'your_password',
  database: 'your_database',
});

// Initialize the session middleware
app.use(session({
  secret: 'your_secret',
  resave: false,
  saveUninitialized: false,
}));

// Define the route for the app
app.get('/check-moderator', (req, res) => {
  // Get the token from the request
  const token = req.query.token;

  // Verify the token
  jwt.verify(token, 'your_secret_key', (err, decoded) => {
    if (err) {
      return res.status(401).send('Invalid token');
    }

    // Connect to the database
    db.connect((err) => {
      if (err) {
        return res.status(500).send('Error connecting to database');
      }

      // Execute the query to check if the user is a moderator
      const query = "SELECT * FROM users WHERE id =? AND moderator = 1";
      db.query(query, [decoded.id], (err, results) => {
        if (err) {
          return res.status(500).send('Error executing query');
        }

        // Return the result of the query
        if (results.length > 0) {
          return res.send(true);
        } else {
          return res.send(false);
        }
      });
    });
  });
});

// Start the server
app.listen(3000, () => {
  console.log('Server started on port 3000');
});
