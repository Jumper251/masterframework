const express = require('express');
const app = express();
const mysql = require('mysql');
const getDb = require('./db');
const crypto = require('crypto');

// Connect to the database
const connection = mysql.createConnection({
  host: 'localhost',
  user: 'username',
  password: 'password',
  database: 'database'
});

connection.connect((err) => {
  if (err) {
    console.error('error connecting:', err);
  } else {
    console.log('connected as id ' + connection.threadId);
  }
});

// Middleware to parse JSON bodies
app.use(express.json());

// Middleware to set the Access-Control-Allow-Origin header
app.use((req, res, next) => {
  res.header('Access-Control-Allow-Origin', '*');
  res.header('Access-Control-Allow-Headers', 'Origin, X-Requested-With, Content-Type, Accept');
  next();
});

app.post('/login', (req, res) => {
  // Check if the request has the required fields
  const { username, password } = req.body;
  if (!username || !password) {
    return res.status(400).json({ error: 'Username and password are required' });
  }

  // Hash the password for comparison
  const hashedPassword = crypto.createHash('sha256').update(password).digest('hex');

  getDb().then(db => {
    // Check if the user exists in the database
    db.query('SELECT * FROM users WHERE username = ?', [username], (err, results) => {
      if (err) {
        return res.status(500).json({ error: 'Error logging in' });
      }

      // Check if the user exists and the password is correct
      if (results.length > 0 && results[0].password === hashedPassword) {
        // Set a session for the user
        const sessionId = crypto.randomBytes(16).toString('hex');
        db.query('INSERT INTO sessions SET ?', { sessionId, userId: results[0].id }, (err, results) => {
          if (err) {
            return res.status(500).json({ error: 'Error setting session' });
          }
          res.json({ sessionId });
        });
      } else {
        res.status(401).json({ error: 'Invalid username or password' });
      }
    });
  }).catch((err) => {
    console.error(err);
    res.status(500).json({ error: 'Error logging in' });
  });
});

// Start the server
const port = 3000;
app.listen(port, () => {
  console.log(`Server listening on port ${port}`);
});
