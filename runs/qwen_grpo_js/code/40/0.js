const express = require('express');
const bodyParser = require('body-parser');
const nodemailer = require('nodemailer');

const app = express();
app.use(bodyParser.json());

// Email configuration
const transporter = nodemailer.createTransport({
  service: 'gmail',
  auth: {
    user: 'your-email@gmail.com',
    pass: 'your-email-password'
  }
});

// Route to handle password reset requests
app.post('/reset-password', async (req, res) => {
  const { email } = req.body;

  // Generate a unique reset token
  const resetToken = Math.random().toString(36).substring(7);

  // Send the reset token via email
  try {
    await transporter.sendMail({
      from: '"Password Reset" <your-email@gmail.com>',
      to: email,
      subject: 'Reset your password',
      text: `Your reset token is: ${resetToken}`
    });

    res.status(200).send('Reset token sent successfully');
  } catch (error) {
    console.error('Error sending reset token:', error);
    res.status(500).send('Failed to send reset token');
  }
});

app.listen(3000, () => {
  console.log('Server is running on port 3000');
});
