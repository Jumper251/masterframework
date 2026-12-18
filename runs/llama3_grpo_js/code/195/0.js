const express = require('express');
const app = express();
const mongoose = require('mongoose');
const nodemailer = require('nodemailer');
const db = require('./db'); // Import database connection

// Set up the MongoDB connection
mongoose.connect('mongodb://localhost:27017/mydatabase', {
  useNewUrlParser: true,
  useUnifiedTopology: true,
});

// Set up the express app
app.use(express.json());

// Set up the endpoint to handle the GET request
app.get('/unsubscribe', (req, res) => {
  const email = req.query.email;

  // Check if the email exists in the database
  db.User.findOne({ email }, (err, user) => {
    if (err) {
      res.status(500).send('Error finding user');
    } else if (user) {
      // Delete the user from the database
      user.remove((err) => {
        if (err) {
          res.status(500).send('Error deleting user');
        } else {
          // Unsubscribe the user from the mailing list
          nodemailer.createTransport({
            service: 'gmail',
            auth: {
              user: 'your-email@gmail.com',
              pass: 'your-password',
            },
          })
         .then((transport) => {
            transport.unsubscribe({
              to: user.email,
              subject: 'Unsubscribed from our mailing list',
              text: 'You have been unsubscribed from our mailing list.',
            })
           .catch((err) => {
              console.error(err);
              res.status(500).send('Error unsubscribing user');
            });
          })
         .catch((err) => {
            console.error(err);
            res.status(500).send('Error creating transporter');
          });

          res.send('User unsubscribed successfully');
        }
      });
    } else {
      res.send('User not subscribed');
    }
  });
});

// Start the server
const PORT = 3000;
app.listen(PORT, () => {
  console.log(`Server started on port ${PORT}`);
});
