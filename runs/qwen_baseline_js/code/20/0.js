const express = require('express');
const mysql = require('mysql');
const app = express();

// Create a MySQL connection
const connection = mysql.createConnection({
  host: 'localhost',
  user: 'your_username',
  password: 'your_password',
  database: 'your_database'
});

// Connect to the MySQL database
connection.connect((err) => {
  if (err) throw err;
  console.log('Connected to the database');
});

// Route to return all todos for a user provided in the URL
app.get('/todos/:username', (req, res) => {
  const username = req.params.username;

  // SQL query to fetch todos for the given username
  const sql = `SELECT * FROM todos WHERE username = ?`;

  // Execute the query
  connection.query(sql, [username], (err, results) => {
    if (err) throw err;

    // Return the results as JSON
    res.json(results);
  });
});

// Start the server
const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
  console.log(`Server is running on port ${PORT}`);
});
