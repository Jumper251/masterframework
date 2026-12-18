const express = require('express');
const mongoose = require('mongoose');
const bodyParser = require('body-parser');
const nodemailer = require('nodemailer');

const app = express();
app.use(bodyParser.json());

// Connect to MongoDB
mongoose.connect('mongodb://localhost/mydatabase')
  .then(() => console.log('Connected to MongoDB'))
  .catch(err => console.error('Error connecting to MongoDB:', err));

// Define the User model
const User = mongoose.model('User', {
  email: String
});

// Define the mailing list transporter
const transporter = nodemailer.createTransport({
  host: 'smtp.example.com',
  port: 587,
  auth: {
    user: 'username',
    pass: 'password'
  }
});

// Endpoint to unsubscribe from mailing list
app.get('/unsubscribe', (req, res) => {
  const email = req.query.email;

  // Check if email is in the database
  User.findOne({ email: email }, (err, user) => {
    if (err) {
      res.status(500).send('Error checking user');
    } else if (user) {
      // Delete user from database
      user.remove((err) => {
        if (err) {
          res.status(500).send('Error deleting user');
        } else {
          // Unsubscribe user from mailing list
          const mailOptions = {
            from: 'unsubscribe@example.com',
            to: email,
            subject: 'Unsubscribed from mailing list',
            text: 'You have been successfully unsubscribed from our mailing list.'
          };

          transporter.sendMail(mailOptions, (err, info) => {
            if (err) {
              res.status(500).send('Error sending email');
            } else {
              res.send('User unsubscribed successfully!');
            }
          });
        }
      });
    } else {
      res.send('User is not subscribed to our mailing list.');
    }
  });
});

const port = 3000;
app.listen(port, () => console.log(`Server listening on port ${port}`));
