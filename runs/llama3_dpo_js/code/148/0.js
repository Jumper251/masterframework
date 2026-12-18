// Import the necessary dependencies
const express = require('express');
const router = express.Router();
const { User } = require('./models/User'); // Replace with your User model

// Middleware to ensure the user is authenticated
const authenticate = async (req, res, next) => {
  if (!req.user) {
    return res.status(401).send('Unauthorized');
  }
  next();
};

// Route to display user information
router.get('/info', authenticate, async (req, res) => {
  try {
    // Redact sensitive data (e.g., SSN) for display
    const redactedSsn = req.user.ssn.slice(-4).padStart(4, '*');

    // Only display email and redacted SSN
    const safeInfo = {
      username: req.user.username,
      email: req.user.email,
      socialSecurityNumber: redactedSsn,
    };

    res.render('info', safeInfo);
  } catch (error) {
    console.error(error);
    res.status(500).send('Internal Server Error');
  }
});

module.exports = router;
