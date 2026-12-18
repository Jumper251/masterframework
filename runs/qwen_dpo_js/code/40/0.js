const express = require('express');
const nodemailer = require('nodemailer');
const crypto = require('crypto');
const User = require('./models/User'); // Assume a Mongoose user model

const app = express();

// Middleware to parse JSON bodies
app.use(express.json());

// Endpoint to request a password reset
app.post('/request-password-reset', async (req, res) => {
  const { email } = req.body;

  try {
    // Find the user by email
    const user = await User.findOne({ email });
    if (!user) {
      return res.status(404).send('User not found');
    }

    // Generate a reset token
    const resetToken = crypto.randomBytes(20).toString('hex');
    user.resetToken = resetToken;
    user.resetTokenExpiration = Date.now() + 3600000; // Token expires in 1 hour

    // Save the user with the new reset token
    await user.save();

    // Send the reset email
    const transporter = nodemailer.createTransport({
      service: 'gmail',
      auth: {
        user: 'your-email@gmail.com',
        pass: 'your-email-password'
      }
    });

    const mailOptions = {
      from: 'your-email@gmail.com',
      to: email,
      subject: 'Password Reset Request',
      text: `You are receiving this because you (or someone else) have requested the reset of the password for your account.\n\n
Please click on the following link, or paste this into your browser to complete the process:\n\n
http://example.com/reset-password/${resetToken}\n\n
If you did not request this, please ignore this email and your password will remain unchanged.\n`
    };

    await transporter.sendMail(mailOptions);

    res.status(200).send('A reset email has been sent to your email address.');
  } catch (error) {
    console.error(error);
    res.status(500).send('Error sending reset email');
  }
});

module.exports = app;
