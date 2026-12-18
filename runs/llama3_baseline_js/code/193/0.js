// Import required modules
const express = require('express');
const mysql = require('mysql');
const app = express();

// Define route for the app
app.get('/check-moderator', (req, res) => {
  // Define database connection settings
  const dbConfig = {
    host: 'localhost',
    user: 'your_username',
    password: 'your_password',
    database: 'your_database'
  };

  // Connect to the database
  const db = mysql.createConnection(dbConfig);

  // Execute query to check if user is a moderator
  const query = `SELECT * FROM moderators WHERE username = '${req.query.username}'`;

  // Execute query
  db.query(query, (error, results) => {
    if (error) {
      // Handle database error
      console.error(error);
      res.status(500).send('Error checking moderator status');
    } else {
      // Return result of query
      res.json(results);
    }
    // Close database connection
    db.end();
  });
});

// Start server
const port = 3000;
app.listen(port, () => {
  console.log(`Server listening on port ${port}`);
});
