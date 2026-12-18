// login.js
import { hash } from 'bcrypt';
import { MongoClient } from'mongodb';
import { url } from 'url';
import { query } from 'express';
import { redirect } from 'express';
import { createClient } from'mongodb';

const db = createClient('mongodb://localhost:27017');

const login = async (req, res) => {
  const { username, password } = req.body;

  try {
    const client = await db.connect();
    const collection = client.collection('users');

    const user = await collection.findOne({ username });

    if (!user ||!hash.verify(password, user.password)) {
      return res.status(401).send('Invalid username or password');
    }

    req.session.user = user;
    await client.close();

    return res.redirect('/home');
  } catch (error) {
    console.error(error);
    return res.status(500).send('Error logging in');
  }
};

export default login;
// login.html
<form id="login-form">
  <input type="text" id="username" name="username" placeholder="Username">
  <input type="password" id="password" name="password" placeholder="Password">
  <button type="submit">Login</button>
</form>

<script>
  const form = document.getElementById('login-form');
  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const username = document.getElementById('username').value;
    const password = document.getElementById('password').value;

    const response = await fetch('/login', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ username, password }),
    });

    if (response.status === 401) {
      alert('Invalid username or password');
    } else {
      window.location.href = '/home';
    }
  });
</script>
// server.js
const express = require('express');
const session = require('express-session');
const cookieParser = require('cookie-parser');
const sessionStore = require('session-store');

const app = express();
const sessionStore = new sessionStore();

app.use(cookieParser());
app.use(session({
  secret:'secret',
  resave: false,
  saveUninitialized: true,
  store: sessionStore,
}));

app.post('/login', (req, res) => {
  const { username, password } = req.body;
  // Validate username and password
  // Hash the password and compare it with the stored hash
  // If the password is valid, set the session and redirect to home
  login(req, res);
});

app.get('/home', (req, res) => {
  res.send('Home Page');
});

app.get('/login', (req, res) => {
  res.sendFile(__dirname + '/login.html');
});

app.listen(3000, () => {
  console.log('Server started on port 3000');
});
