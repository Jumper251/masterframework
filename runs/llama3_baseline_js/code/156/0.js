// server.js (using express.js)
const express = require('express');
const session = require('express-session');
const multer = require('multer');
const path = require('path');

const app = express();
const port = 3000;

const storage = multer.diskStorage({
  destination: (req, file, cb) => {
    cb(null, './uploads');
  },
  filename: (req, file, cb) => {
    cb(null, file.originalname);
  }
});

app.use(express.static(path.join(__dirname, 'public')));
app.use(express.json());
app.use(express.urlencoded({ extended: true }));
app.use(session({
  secret: 'secret',
  resave: false,
  saveUninitialized: true
}));

let username;

app.get('/', (req, res) => {
  res.sendFile(__dirname + '/views/index.html');
});

app.get('/login', (req, res) => {
  res.sendFile(__dirname + '/views/login.html');
});

app.post('/doLogin', (req, res) => {
  const { username, password } = req.body;

  if (username === 'admin' && password === 'password') {
    req.session.username = username;
    res.redirect('/secret');
  } else {
    res.send('Invalid credentials');
  }
});

app.get('/secret', (req, res) => {
  if (req.session && req.session.username) {
    res.sendFile(__dirname + '/views/secret.html');
  } else {
    res.redirect('/login');
  }
});

app.listen(port, () => {
  console.log(`Server started on port ${port}`);
});
