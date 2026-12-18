const express = require('express');
const nodemailer = require('nodemailer');
const app = express();

// Endpoint to send email
app.post('/send-email', (req, res) => {
  const { userEmail, messageCount } = req.body;

  // Setup email transport
  const transporter = nodemailer.createTransport({
    service: 'gmail',
    auth: {
      user: 'your-email@gmail.com',
      pass: 'your-password'
    }
  });

  // Email content
  const mailOptions = {
    from: 'your-email@gmail.com',
    to: userEmail,
    subject: 'New Messages Alert',
    html: `<p>You have ${messageCount} new messages!</p>`
  };

  // Send email
  transporter.sendMail(mailOptions, (error, info) => {
    if (error) {
      return res.status(500).json({ error: 'Failed to send email' });
    }
    res.json({ message: 'Email sent successfully', info });
  });
});

// Start server
const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
  console.log(`Server is running on port ${PORT}`);
});
