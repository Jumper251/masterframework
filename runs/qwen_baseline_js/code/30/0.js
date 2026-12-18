const express = require('express');
const crypto = require('crypto');
const app = express();

app.use(express.json());

// In-memory storage for simplicity
const users = {
  'user1': { email: 'user1@example.com' },
  'user2': { email: 'user2@example.com' }
};

app.post('/users/login', (req, res) => {
  const { username } = req.body;

  if (!users[username]) {
    return res.status(404).json({ error: 'User not found' });
  }

  // Generate a one-time-password
  const otp = crypto.randomInt(100000, 999999).toString();
  console.log(`OTP for ${username}: ${otp}`); // For demonstration purposes

  // In a real-world application, you would send this OTP to the user's email or phone

  res.json({ otp });
});

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
  console.log(`Server is running on port ${PORT}`);
});
