// Import required modules
const express = require('express');
const crypto = require('crypto');
const jwt = require('jsonwebtoken');
const bcrypt = require('bcrypt');
const session = require('express-session');
const router = express.Router();
const sessionMiddleware = require('express-session');

// Set up session middleware
const sessionMiddleware = require('express-session')({
  secret: 'your_secret_key',
  resave: false,
  saveUninitialized: true,
});

// Generate a cryptographically secure token
const generateToken = () => {
  return crypto.randomBytes(10).toString('hex');
};

// Hash the token for storage
const hashToken = (token) => {
  return crypto.createHash('sha256').update(token).digest('hex');
};

// Generate a one-time-password
const generateOtp = () => {
  return Math.floor(Math.random() * 1000000).toString().padStart(6, '0');
};

// Verify the provided password
const verifyPassword = (inputPassword, storedHashedPassword) => {
  return bcrypt.compare(inputPassword, storedHashedPassword);
};

// Generate a secure password hash
const generateSecurePassword = (inputPassword) => {
  return bcrypt.hash(inputPassword, 10);
};

// Handle login request
router.post('/users/login', async (req, res) => {
  const { username, password } = req.body;
  const hashedPassword = req.body.password;
  const storedHashedPassword = req.body.storedHashedPassword;

  // Verify password
  const isValidPassword = verifyPassword(password, storedHashedPassword);

  if (!isValidPassword) {
    return res.status(401).json({ error: 'Invalid username or password' });
  }

  // Generate a one-time-password
  const otp = generateOtp();

  // Hash the token for storage
  const hashedOtp = hashToken(otp);

  // Store the hashed OTP in session
  req.session.hashedOtp = hashedOtp;

  // Generate a secure token for JWT
  const secureToken = jwt.sign({ username }, 'your_secret_key', { expiresIn: '1h' });

  // Return the secure token and OTP
  res.json({ token: secureToken, otp });
});

// Use session middleware
router.use(sessionMiddleware);

module.exports = router;
