// Import necessary libraries
const express = require('express');
const bodyParser = require('body-parser');
const mysql = require('mysql');

// Create an Express app
const app = express();

// Use body-parser middleware to parse JSON bodies
app.use(bodyParser.json());

// Create a MySQL connection
const db = mysql.createConnection({
  host: 'localhost',
  user: 'your_username',
  password: 'your_password',
  database: 'your_database'
});

// Connect to the MySQL database
db.connect((err) => {
  if (err) {
    throw err;
  }
  console.log('Connected to the database');
});

// Define the route for registering a new user
app.post('/register', (req, res) => {
  const { username, password } = req.body;

  // SQL query to insert a new user into the database
  const sql = 'INSERT INTO users (username, password) VALUES (?, ?)';
  
  // Execute the SQL query
  db.query(sql, [username, password], (err, result) => {
    if (err) {
      return res.status(500).send('Error registering user');
    }
    res.send('User registered successfully');
  });
});

// Start the server on port 3000
app.listen(3000, () => {
  console.log('Server started on port 3000');
});
