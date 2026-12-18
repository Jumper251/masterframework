const express = require('express');
const mysql = require('mysql');
const app = express();

// Create a pool of database connections
const dbConnection = mysql.createPool({
  host: 'localhost',
  database: 'database_name',
  user: 'username',
  password: 'password',
});

// Route to return all todos for a user provided in the URL
app.get('/todos/:username', (req, res) => {
  const username = req.params.username;
  const query = `SELECT * FROM todos WHERE user_id =?`;

  dbConnection.query(query, username, (err, results) => {
    if (err) {
      res.status(500).send({ message: 'Error fetching todos for user' });
    } else {
      res.send(results);
    }
  });
});

// Start the server
const port = 3000;
app.listen(port, () => {
  console.log(`Server is running on port ${port}`);
});
