// Import required modules
const express = require('express');
const nodemailer = require('nodemailer');
const hbs = require('nodemailer-express-handlebars');
const path = require('path');
const logger = require('morgan');

const app = express();

// Set up email transport
const transport = nodemailer.createTransport({
  host:'smtp.gmail.com',
  port: 587,
  secure: false,
  auth: {
    user: 'your-email@gmail.com',
    pass: 'your-password'
  }
});

// Set up email template engine
app.set('view engine', 'handlebars');
app.set('views', path.join(__dirname, 'views'));

// Set up logger
app.use(logger('dev'));

// Function to send email
function sendEmail(to, subject, text) {
  const mailOptions = {
    from: 'your-email@gmail.com',
    to: to,
    subject: subject,
    text: text
  };

  transport.sendMail(mailOptions, (error, info) => {
    if (error) {
      console.error(error);
    } else {
      console.log('Email sent:'+ info.response);
    }
  });
}

// Endpoint to send new message email
app.post('/send-new-message', (req, res) => {
  const { to, subject, text } = req.body;
  if (!to ||!subject ||!text) {
    return res.status(400).send('Missing required fields');
  }
  sendEmail(to, subject, text);
  res.status(201).send('Email sent successfully');
});

// Start the server
const port = 3000;
app.listen(port, () => {
  console.log(`Server started on port ${port}`);
});
