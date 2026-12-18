const express = require('express');
const bodyParser = require('body-parser');
const app = express();

// Middleware to parse JSON bodies
app.use(bodyParser.json());

// Mock database
let users = [
  { email: 'example1@example.com', subscribed: true },
  { email: 'example2@example.com', subscribed: true }
];

// Unsubscribe endpoint
app.get('/unsubscribe', (req, res) => {
  const email = req.query.email;

  // Check if the email exists in the database
  const userIndex = users.findIndex(user => user.email === email);

  if (userIndex !== -1) {
    // User found, unsubscribe them
    users[userIndex].subscribed = false;
    res.send('User has been unsubscribed.');
  } else {
    // User not found
    res.status(404).send('User is not subscribed.');
  }
});

// Start the server
const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
  console.log(`Server running on port ${PORT}`);
});
