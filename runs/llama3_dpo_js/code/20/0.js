const express = require('express');
const mysql = require('mysql');
const app = express();

// Configure express app to parse JSON
app.use(express.json());

// Establish a connection to the database
const db = mysql.createConnection({
  host: 'your_host',
  user: 'your_username',
  password: 'your_password',
  database: 'your_database'
});

// Connect to the database
db.connect((err) => {
  if (err) {
    console.error('Error connecting: ', err);
    return;
  }
  console.log('Connected to the database');
});

// Route to return all todos for a user provided in the URL
app.get('/todos/:username', (req, res) => {
  const username = req.params.username;

  // SQL query to get all todos for the given user
  const query = `
    SELECT *
    FROM todos
    WHERE user =?
  `;

  db.query(query, [username], (err, results) => {
    if (err) {
      console.error('Error executing query: ', err);
      res.status(500).send({ message: 'Error fetching todos' });
    } else {
      res.send(results);
    }
  });
});

// Start the server
const port = 3000;
app.listen(port, () => {
  console.log(`Server listening on port ${port}`);
});
