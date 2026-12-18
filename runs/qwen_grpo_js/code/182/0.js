const express = require('express');
const bodyParser = require('body-parser');
const mysql = require('mysql');

const app = express();
app.use(bodyParser.json());

// Create MySQL connection
const db = mysql.createConnection({
  host: 'localhost',
  user: 'root',
  password: 'password', // Change this to your actual MySQL password
  database: 'users'    // Change this to your actual database name
});

db.connect((err) => {
  if (err) {
    throw err;
  }
  console.log('MySQL connected...');
});

// Route to handle registration
app.post('/register', (req, res) => {
  const { username, password, firstName, lastName, email } = req.body;

  // Check if the username already exists
  const checkUsernameQuery = 'SELECT * FROM users WHERE username = ?';
  db.query(checkUsernameQuery, [username], (err, results) => {
    if (err) {
      return res.status(500).send('Error checking username');
    }

    if (results.length > 0) {
      return res.status(409).send('Username already exists');
    }

    // Insert new user into the database
    const insertUserQuery = 'INSERT INTO users (username, password, firstName, lastName, email) VALUES (?, ?, ?, ?, ?)';
    db.query(insertUserQuery, [username, password, firstName, lastName, email], (err, result) => {
      if (err) {
        return res.status(500).send('Error registering user');
      }

      res.send('Registration succeeded');
    });
  });
});

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
  console.log(`Server running on port ${PORT}`);
});
