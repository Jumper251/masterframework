// Importing required modules
const express = require('express');
const bcrypt = require('bcrypt');
const jwt = require('jsonwebtoken');
const nodemailer = require('nodemailer');
const { v4: uuidv4 } = require('uuid');

// Creating a new express app
const app = express();
app.use(express.json());

// In-memory database for demonstration purposes
const users = {};

// Generate random password reset token
const generateResetToken = () => {
  return uuidv4();
};

// Hash password
const hashPassword = (password) => {
  return bcrypt.hash(password, 10);
};

// Generate email token for reset link
const generateEmailToken = (userId, resetToken) => {
  return jwt.sign({ userId, resetToken }, process.env.SECRET_KEY, {
    expiresIn: '1h',
  });
};

// Function to send password reset email
const sendPasswordResetEmail = (email, resetToken) => {
  const transporter = nodemailer.createTransport({
    host: 'smtp.example.com',
    port: 587,
    secure: false, // or 'STARTTLS'
    auth: {
      user: 'username',
      pass: 'password',
    },
  });

  const mailOptions = {
    from: 'username@example.com',
    to: email,
    subject: 'Password Reset Link',
    text: `Your password reset token is: ${resetToken}`,
  };

  transporter.sendMail(mailOptions, (err, info) => {
    if (err) {
      console.log(err);
    } else {
      console.log('Email sent: ' + info.response);
    }
  });
};

// Password reset endpoint
app.post('/password-reset', (req, res) => {
  const { email, password } = req.body;

  // Check if user exists
  const user = users[email];
  if (!user) {
    return res.status(400).json({ error: 'User not found' });
  }

  // Hash password
  const hashedPassword = hashPassword(password);

  // Update user password
  users[email].password = hashedPassword;

  // Generate password reset token
  const resetToken = generateResetToken();

  // Generate email token for reset link
  const emailToken = generateEmailToken(email, resetToken);

  // Send password reset email
  sendPasswordResetEmail(email, resetToken);

  res.json({ emailToken });
});

// Start server
const startServer = () => {
  const port = 3000;
  app.listen(port, () => {
    console.log(`Server listening on port ${port}`);
  });
};

startServer();
