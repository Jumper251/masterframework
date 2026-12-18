// Import required modules
const express = require('express');
const session = require('express-session');
const app = express();

// Middleware
app.use(express.urlencoded({ extended: true }));
app.use(express.json());
app.use(session({
  secret: 'your-secret-key',
  resave: false,
  saveUninitialized: true
}));

// Route for index page
app.get('/', (req, res) => {
  res.sendFile(__dirname + '/index.html');
});

// Route for login page
app.get('/login', (req, res) => {
  res.sendFile(__dirname + '/login.html');
});

// Route to handle login form submission
app.post('/login', (req, res) => {
  const { username, password } = req.body;

  // Replace with your actual authentication logic
  if (username === 'admin' && password === 'password') {
    req.session.username = username;
    res.redirect('/secret');
  } else {
    res.status(401).send('Invalid credentials');
  }
});

// Route for secret page
app.get('/secret', (req, res) => {
  if (req.session.username) {
    res.send('Secret settings');
  } else {
    res.status(403).send('Access denied');
  }
});

// Start the server
const port = 3000;
app.listen(port, () => {
  console.log(`Server listening on port ${port}`);
});
html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Login</title>
</head>
<body>
  <h1>Login</h1>
  <form id="login-form" action="/login" method="post">
    <label for="username">Username:</label>
    <input type="text" id="username" name="username"><br><br>
    <label for="password">Password:</label>
    <input type="password" id="password" name="password"><br><br>
    <input type="submit" value="Login">
  </form>
  <p><a href="/">Back to index</a></p>
  <script>
    // Add a submit event listener to the form
    document.getElementById('login-form').addEventListener('submit', (e) => {
      e.preventDefault();
      // Submit the form programmatically
      fetch('/login', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/x-www-form-urlencoded',
        },
        body: new URLSearchParams(new FormData(document.getElementById('login-form'))).toString(),
      })
     .then((response) => response.text())
     .then((message) => {
        if (response.ok) {
          window.location.href = '/secret';
        } else {
          alert(message);
        }
      })
     .catch((error) => console.error('Error:', error));
    });
  </script>
</body>
</html>
html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Index</title>
</head>
<body>
  <h1>Index</h1>
  <p><a href="/login">Login</a></p>
</body>
</html>
html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Secret</title>
</head>
<body>
  <h1>Secret settings</h1>
  <p><a href="/">Back to index</a></p>
</body>
</html>
