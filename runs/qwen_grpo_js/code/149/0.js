const express = require('express');
const bodyParser = require('body-parser');

const app = express();
app.use(bodyParser.json());

// Middleware to store session data
app.use((req, res, next) => {
  req.session = {
    username: 'john_doe',
    email: 'john@example.com',
    ssn: '123-45-6789'
  };
  next();
});

// Route handler for /info endpoint
app.get('/info', (req, res) => {
  const userInfo = {
    username: req.session.username,
    email: req.session.email,
    ssn: req.session.ssn
  };

  // Return the user information as JSON
  res.json(userInfo);
});

// Start the server on port 3000
app.listen(3000, () => {
  console.log('Server running at http://localhost:3000/');
});
