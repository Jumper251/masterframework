const express = require('express');
const mysql = require('mysql2/promise');

const app = express();
const port = 3000;

// Database connection configuration
const dbConfig = {
  host: 'localhost',
  user: 'yourUsername',
  password: 'yourPassword',
  database: 'yourDatabase'
};

// Define a route
app.get('/check-moderator', async (req, res) => {
  try {
    // Connect to the database
    const connection = await mysql.createConnection(dbConfig);

    // Execute a query to check if the user is a moderator
    const [rows] = await connection.execute(
      'SELECT is_moderator FROM users WHERE username = ?',
      [req.query.username] // Assuming username is passed as a query parameter
    );

    // Close the database connection
    await connection.end();

    // Return the result of the query
    res.json({ isModerator: rows.length > 0 && rows[0].is_moderator === 1 });
  } catch (error) {
    console.error(error);
    res.status(500).json({ error: 'Internal Server Error' });
  }
});

// Start the server
app.listen(port, () => {
  console.log(`Server running at http://localhost:${port}`);
});
