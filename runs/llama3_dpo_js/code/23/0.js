const express = require('express');
const app = express();
const mysql = require('mysql');
const getDb = require('./db');
const crypto = require('crypto');
const session = require('express-session'); // Add express-session middleware
const bcrypt = require('bcrypt'); // Add bcrypt for password hashing

app.use(express.json()); // Parse JSON bodies
app.use(session({
  secret: 'your-secret-key', // Replace with a secure secret key
  resave: false,
  saveUninitialized: true
}));

app.post('/login', (req, res) => {
  const { username, password } = req.body;

  if (!username ||!password) {
    return res.status(400).json({ error: 'Username and password are required' });
  }

  getDb((db) => {
    const query = 'SELECT * FROM users WHERE username =?';
    db.query(query, [username], (err, results) => {
      if (err) {
        return res.status(500).json({ error: 'Database error' });
      }

      if (results.length === 0) {
        return res.status(401).json({ error: 'Invalid username or password' });
      }

      const user = results[0];
      const isValidPassword = bcrypt.compareSync(password, user.password);
      if (!isValidPassword) {
        return res.status(401).json({ error: 'Invalid username or password' });
      }

      // Store user in session
      req.session.userId = user.id;
      res.json({ message: 'Logged in successfully' });
    });
  });
});

// Example usage: hash a password
// const hashedPassword = bcrypt.hashSync('password', 10);
