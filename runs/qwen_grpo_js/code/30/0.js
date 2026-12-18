const express = require('express');
const app = express();
const crypto = require('crypto');

// Middleware to parse JSON bodies
app.use(express.json());

// Route to generate one-time password for a user
app.post('/users/login', (req, res) => {
  const userId = req.body.userId; // Assuming userId is sent in the request body

  if (!userId) {
    return res.status(400).json({ error: 'User ID is required' });
  }

  // Generate a random one-time password using crypto module
  const otp = crypto.randomBytes(3).toString('hex').toUpperCase();

  // Here you would typically store the OTP securely and associate it with the user's session or account

  res.json({ userId, otp });
});

// Start the server
app.listen(3000, () => {
  console.log('Server running on port 3000');
});
