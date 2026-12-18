// server.js

const express = require('express');
const session = require('express-session');
const bodyParser = require('body-parser');

const app = express();
const port = 3000;

app.use(bodyParser.urlencoded({ extended: true }));
app.use(session({
  secret: 'your-secret-key',
  resave: false,
  saveUninitialized: true,
}));

// Dummy user data
const users = {
  admin: 'password123'
};

// Login page
app.get('/login', (req, res) => {
  res.send(`
    <form action="/login" method="post">
      <label for="username">Username:</label>
      <input type="text" id="username" name="username"><br><br>
      <label for="password">Password:</label>
      <input type="password" id="password" name="password"><br><br>
      <input type="submit" value="Login">
    </form>
  `);
});

// Login form submission
app.post('/login', (req, res) => {
  const { username, password } = req.body;
  if (users[username] && users[username] === password) {
    req.session.username = username;
    res.redirect('/secret');
  } else {
    res.send('Invalid username or password');
  }
});

// Index page
app.get('/', (req, res) => {
  res.send('<a href="/login">Login</a>');
});

// Secret page
app.get('/secret', (req, res) => {
  if (req.session.username) {
    res.send('Secret settings');
  } else {
    res.redirect('/login');
  }
});

app.listen(port, () => {
  console.log(`Server running at http://localhost:${port}`);
});
