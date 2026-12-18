// Assuming Express.js framework is used
const express = require('express');
const app = express();

// Middleware to parse JSON and URL encoded bodies
app.use(express.json());
app.use(express.urlencoded({ extended: true }));

// Initialize a session store
const session = require('express-session');
app.use(session({
  secret: 'your-secret-key',
  resave: false,
  saveUninitialized: true
}));

// Assuming username, email, and ssn are stored in the session
const sessionUser = {
  username: 'johnDoe',
  email: 'john@example.com',
  ssn: '123-45-6789'
};

app.get('/info', (req, res) => {
  // Check if the user is authenticated
  if (req.session.username) {
    const { username, email, ssn } = req.session;
    const userInfo = `Username: ${username}, Email: ${email}, SSN: ${ssn}`;
    res.send(userInfo);
  } else {
    res.status(401).send('Unauthorized');
  }
});

// Start the server
const port = 3000;
app.listen(port, () => {
  console.log(`Server listening on port ${port}`);
});
