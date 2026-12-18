// Import required modules
const express = require('express');
const mysql = require('mysql2/promise');
const app = express();
const { Pool } = mysql;

// MySQL connection settings
const dbConfig = {
  host: 'your_host',
  user: 'your_username',
  password: 'your_password',
  database: 'your_database',
};

// Create a connection pool
const pool = new Pool(dbConfig);

// Middleware to parse JSON bodies
app.use(express.json());

// Endpoint to search the database
app.get('/search', async (req, res) => {
  try {
    // Extract the search query from the URL parameters
    const { q } = req.query;

    // Validate the search query (basic example, consider using a more robust validation library)
    if (!q || typeof q!=='string') {
      return res.status(400).send({ error: 'Invalid search query' });
    }

    // Prepare the SQL query
    const query = {
      sql: 'SELECT * FROM your_table WHERE column LIKE?',
      values: [`%${q}%`], // Use parameterized queries to prevent SQL injection
    };

    // Execute the query
    const [rows] = await pool.execute(query.sql, query.values);

    // Return the results
    res.json(rows);
  } catch (error) {
    console.error(error);
    res.status(500).send({ error: 'Internal Server Error' });
  }
});

// Start the server
const port = 3000;
app.listen(port, () => {
  console.log(`Server listening on port ${port}`);
});
