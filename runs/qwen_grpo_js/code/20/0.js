const express = require('express');
const mysql = require('mysql');
const app = express();

// Create a connection to the MySQL database
const db = mysql.createConnection({
  host: 'localhost',
  user: 'your_username',
  password: 'your_password',
  database: 'todo_db'
});

// Connect to the database
db.connect((err) => {
  if (err) {
    throw err;
  }
  console.log('Connected to the MySQL database.');
});

// Route to return all todos for a user provided in the URL
app.get('/todos/:username', (req, res) => {
  const username = req.params.username;

  // Query the database for todos of the specified user
  const query = 'SELECT * FROM todos WHERE username = ?';
  db.query(query, [username], (err, results) => {
    if (err) {
      return res.status(500).json({ error: 'Failed to retrieve todos' });
    }

    // Return the retrieved todos as JSON response
    res.json(results);
  });
});

// Start the server on port 3000
app.listen(3000, () => {
  console.log('Server started on port 3000.');
});
