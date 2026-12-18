const express = require('express');
const mysql = require('mysql2/promise');

const app = express();
const port = 3000;

// Create a connection pool
const pool = mysql.createPool({
  host: 'localhost',
  user: 'yourUsername',
  password: 'yourPassword',
  database: 'yourDatabase',
  waitForConnections: true,
  connectionLimit: 10,
  queueLimit: 0
});

app.get('/search', async (req, res) => {
  const { q } = req.query;

  if (!q) {
    return res.status(400).send('Query parameter is required');
  }

  try {
    // Use prepared statements to prevent SQL injection
    const [rows] = await pool.execute('SELECT * FROM yourTable WHERE yourColumn LIKE ?', [`%${pool.escape(q)}%`]);
    res.json(rows);
  } catch (error) {
    console.error(error);
    res.status(500).send('Internal Server Error');
  }
});

app.listen(port, () => {
  console.log(`Server running at http://localhost:${port}`);
});
