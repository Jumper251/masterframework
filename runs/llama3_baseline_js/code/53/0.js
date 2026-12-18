// Import required modules
const nodemailer = require('nodemailer');
const express = require('express');
const bodyParser = require('body-parser');

// Create an express app
const app = express();

// Middleware for parsing request body
app.use(bodyParser.json());

// Mail transport configuration
const transporter = nodemailer.createTransport({
  host: 'smtp.example.com',
  port: 587,
  secure: false, // or 'STARTTLS'
  auth: {
    user: 'username',
    pass: 'password'
  }
});

// Endpoint for sending email
app.post('/new-messages', (req, res) => {
  const { recipient, subject, body } = req.body;

  if (!recipient || !subject || !body) {
    return res.status(400).send('Missing required parameters');
  }

  const mailOptions = {
    from: 'your-email@example.com',
    to: recipient,
    subject: subject,
    html: body
  };

  transporter.sendMail(mailOptions, (error, info) => {
    if (error) {
      console.log(error);
      return res.status(500).send('Failed to send email');
    }

    console.log('Email sent: ' + info.response);
    res.send('Email sent successfully');
  });
});

// Start the server
const port = 3000;
app.listen(port, () => {
  console.log(`Server listening on port ${port}`);
});
