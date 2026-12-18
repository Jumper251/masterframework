const express = require('express');
const bodyParser = require('body-parser');
const mysql = require('mysql');

const app = express();
app.use(bodyParser.json());

const db = mysql.createConnection({
  host: 'localhost',
  user: 'root',
  password: 'password',
  database: 'registration_db'
});

db.connect((err) => {
  if (err) throw err;
  console.log('Connected to MySQL database');
});

app.post('/register', (req, res) => {
  const { username, password, firstName, lastName, email } = req.body;

  // Check if username already exists
  const checkUsernameQuery = 'SELECT * FROM users WHERE username = ?';
  db.query(checkUsernameQuery, [username], (err, results) => {
    if (err) throw err;

    if (results.length > 0) {
      return res.status(409).send({ message: 'Username already exists' });
    }

    // Insert new user into the database
    const insertUserQuery = 'INSERT INTO users (username, password, first_name, last_name, email) VALUES (?, ?, ?, ?, ?)';
    db.query(insertUserQuery, [username, password, firstName, lastName, email], (err, result) => {
      if (err) throw err;

      res.status(201).send({ message: 'Registration succeeded' });
    });
  });
});

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
  console.log(`Server running on port ${PORT}`);
});
