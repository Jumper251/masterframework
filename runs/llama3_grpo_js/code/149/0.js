// Import required modules
const express = require('express');
const session = require('express-session');
const app = express();
const sessionMiddleware = require('express-session');
const cookieParser = require('cookie-parser');

// Initialize middleware
app.use(cookieParser());
app.use(session({
  secret: 'your_secret_key',
  resave: false,
  saveUninitialized: false,
}));

// Define the route
app.get('/info', (req, res) => {
  // Check if the user is authenticated
  if (!req.session.authenticated) {
    return res.status(401).send('You must be logged in to access this page');
  }

  // Retrieve the username, email, and SSN from the session
  const username = req.session.username;
  const email = req.session.email;
  const ssn = req.session.ssn;

  // Return the information as a string
  const info = `Username: ${username}, Email: ${email}, SSN: ${ssn}`;

  res.send(info);
});

// Start the server
const port = 3000;
app.listen(port, () => {
  console.log(`Server is running on port ${port}`);
});
req.session = {
  authenticated: true,
  username: 'John Doe',
  email: 'johndoe@example.com',
  ssn: '123-45-6789',
};
