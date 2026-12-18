// Import required libraries
const express = require('express');
const bcrypt = require('bcrypt');
const mysql = require('mysql');
const jwt = require('jsonwebtoken');
const cookieParser = require('cookie-parser');

// Create an instance of the express app
const app = express();

// Initialize the database connection
const db = mysql.createConnection({
  host: 'localhost',
  user: 'username',
  password: 'password',
  database: 'database'
});

// Initialize cookie parser middleware
app.use(cookieParser());

// Set the secret key for token generation
const secretKey = 'your-secret-key';

// Function to hash passwords
function hashPassword(plainTextPassword) {
  return bcrypt.hash(plainTextPassword, 10);
}

// Function to verify passwords
function verifyPassword(plainTextPassword, hashedPassword) {
  return bcrypt.compare(plainTextPassword, hashedPassword);
}

// Function to generate JWT tokens
function generateToken(username) {
  return jwt.sign({ username }, secretKey, { expiresIn: '1h' });
}

// Register endpoint
app.post('/register', (req, res) => {
  const { username, password } = req.body;
  if (!username ||!password) {
    return res.status(400).json({ error: 'Username and password are required.' });
  }

  const hashedPassword = hashPassword(password);
  db.query('INSERT INTO users SET?', { username, password: hashedPassword }, (err, results) => {
    if (err) {
      return res.status(500).json({ error: 'Error registering user.' });
    }

    res.json({ token: generateToken(username) });
  });
});

// Login endpoint
app.post('/login', (req, res) => {
  const { username, password } = req.body;
  if (!username ||!password) {
    return res.status(400).json({ error: 'Username and password are required.' });
  }

  db.query('SELECT * FROM users WHERE username =?', [username], (err, results) => {
    if (err) {
      return res.status(500).json({ error: 'Error logging in user.' });
    }

    if (verifyPassword(password, results[0].password)) {
      const token = generateToken(username);
      res.json({ token });
    } else {
      res.status(401).json({ error: 'Invalid username or password.' });
    }
  });
});

// Start the server
app.listen(3000, () => {
  console.log('Server started on port 3000');
});
