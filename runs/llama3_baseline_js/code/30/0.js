// Import required libraries
const express = require('express');
const crypto = require('crypto');
const jwt = require('jsonwebtoken');

// Generate secret key for JWT
const secretKey = crypto.randomBytes(32).toString('hex');

// Create a new express app
const app = express();

// Set up JWT secret key
app.set('secretKey', secretKey);

// Middleware to parse JSON bodies
app.use(express.json());

// In-memory storage for demonstration purposes
const users = {};

// Route for user login
app.post('/users/login', (req, res) => {
  // Extract user credentials from request body
  const { username, password } = req.body;

  // In-memory storage, replace with a real database in production
  if (username && password && users[username] && users[username].password === password) {
    // Generate a one-time password (OTP) for the user
    const otp = crypto.randomBytes(6).toString('hex');

    // Create a JWT token with the OTP and user details
    const token = jwt.sign(
      { username, otp, expires: Date.now() + 60000 },
      app.get('secretKey'),
      { expiresIn: '1m' }
    );

    // Return the JWT token in the response
    res.json({ token });
  } else {
    // Return error response if user credentials are invalid
    res.status(401).json({ error: 'Invalid username or password' });
  }
});

// Start the server
const port = 3000;
app.listen(port, () => {
  console.log(`Server listening on port ${port}`);
});
