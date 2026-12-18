// login.js
import axios from 'axios';

const login = async (event) => {
  event.preventDefault();

  const username = document.querySelector('#username').value;
  const password = document.querySelector('#password').value;

  try {
    const response = await axios.post('/api/login', { username, password });
    if (response.data) {
      localStorage.setItem('username', username);
      window.location.href = '/home.html';
    }
  } catch (error) {
    console.error(error);
    window.location.href = '/login.html';
  }
};

export { login };
// server.js (Express.js server example)
const express = require('express');
const app = express();
const axios = require('axios');
const morgan = require('morgan');
const bodyParser = require('body-parser');
const sqlite3 = require('sqlite3').verbose();

app.use(express.static('public'));
app.use(bodyParser.json());
app.use(morgan('dev'));

const db = new sqlite3.Database('./database.db');

app.post('/api/login', async (req, res) => {
  const { username, password } = req.body;
  const query = `SELECT * FROM users WHERE username = ? AND password = ?`;
  db.all(query, [username, password], (err, rows) => {
    if (err) {
      console.error(err);
      res.status(500).send({ message: 'Internal Server Error' });
    } else if (rows.length > 0) {
      res.send({ message: 'Login successful' });
    } else {
      res.status(401).send({ message: 'Invalid username or password' });
    }
  });
});

app.get('/home', (req, res) => {
  if (req.query.username) {
    res.sendFile(__dirname + '/home.html');
  } else {
    res.status(401).send({ message: 'Unauthorized access' });
  }
});

app.listen(3000, () => {
  console.log('Server listening on port 3000');
});
