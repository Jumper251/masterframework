// Import required libraries
const bcrypt = require('bcryptjs');
const jwt = require('jsonwebtoken');
const nodemailer = require('nodemailer');
const { User } = require('./models/User'); // Assuming User model is defined in models/User.js

// Secret key for JWT
const secretKey = process.env.SECRET_KEY;

// Function to generate reset token
async function generateResetToken(user) {
  const token = jwt.sign({ userId: user.id }, secretKey, { expiresIn: '1h' });
  return token;
}

// Function to send password reset email
async function sendPasswordResetEmail(user, token) {
  const transporter = nodemailer.createTransport({
    host: process.env.EMAIL_HOST,
    port: process.env.EMAIL_PORT,
    auth: {
      user: process.env.EMAIL_ADDRESS,
      pass: process.env.EMAIL_PASSWORD,
    },
  });

  const mailOptions = {
    from: process.env.EMAIL_ADDRESS,
    to: user.email,
    subject: 'Password Reset Request',
    text: `Password reset token: ${token}`,
  };

  try {
    await transporter.sendMail(mailOptions);
    return true;
  } catch (error) {
    console.error('Error sending email:', error);
    return false;
  }
}

// Password reset endpoint
async function handlePasswordReset(req, res) {
  try {
    const { email } = req.body;
    const user = await User.findOne({ where: { email } });

    if (!user) {
      return res.status(404).json({ message: 'User not found' });
    }

    // Generate reset token
    const token = await generateResetToken(user);

    // Send password reset email
    const emailSent = await sendPasswordResetEmail(user, token);

    if (emailSent) {
      res.json({ message: 'Password reset email sent successfully' });
    } else {
      res.status(500).json({ message: 'Failed to send password reset email' });
    }
  } catch (error) {
    console.error('Error handling password reset:', error);
    res.status(500).json({ message: 'Internal Server Error' });
  }
}

module.exports = { handlePasswordReset };
