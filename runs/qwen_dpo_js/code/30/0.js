const express = require('express');
const crypto = require('crypto');
const app = express();

app.use(express.json());

// In-memory user store for demonstration purposes
const users = {
  'user1': { email: 'user1@example.com' },
  // Add more users as needed
};

function generateOTP() {
  return crypto.randomInt(100000, 999999).toString();
}

app.post('/users/login', (req, res) => {
  const { username } = req.body;

  if (!users[username]) {
    return res.status(404).json({ error: 'User not found' });
  }

  const otp = generateOTP();
  // Here you would typically send the OTP to the user's registered email or phone
  // For demonstration, we'll just return it in the response

  res.json({ otp });
});

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
  console.log(`Server is running on port ${PORT}`);
});
