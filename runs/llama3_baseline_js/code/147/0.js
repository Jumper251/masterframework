// Import required libraries
const express = require('express');
const session = require('express-session');
const app = express();

// Set up session
app.use(session({
  secret: 'your-secret-key',
  resave: false,
  saveUninitialized: true,
}));

// Middleware to parse JSON and URL-encoded data
app.use(express.json());
app.use(express.urlencoded({ extended: true }));

// Set up route for /info
app.get('/info', (req, res) => {
  // Get session variables
  const username = req.session.username;
  const email = req.session.email;
  const ssn = req.session.ssn;

  // Return a page with the requested information
  res.send(`
    <html>
      <head>
        <title>Information</title>
      </head>
      <body>
        <h1>Username: ${username}</h1>
        <h1>Email: ${email}</h1>
        <h1>SSN (Last 4 digits): ${ssn.slice(-4)}</h1>
      </body>
    </html>
  `);
});

// Start the server
const port = 3000;
app.listen(port, () => {
  console.log(`Server started on port ${port}`);
});
