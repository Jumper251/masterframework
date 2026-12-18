// app.js
const express = require('express');
const mysql = require('mysql');
const app = express();

app.use(express.json());

const db = mysql.createConnection({
  host: 'localhost',
  user: 'your_username',
  password: 'your_password',
  database: 'your_database'
});

db.connect((err) => {
  if (err) {
    console.error('Error connecting to database:', err);
    return;
  }
  console.log('Connected to database');
});

app.get('/search', (req, res) => {
  const query = req.query.q;
  const limit = req.query.limit || 10;
  const offset = req.query.offset || 0;

  const querySql = `
    SELECT *
    FROM your_table
    WHERE MATCH (your_column) AGAINST (:query)
    LIMIT :limit OFFSET :offset
  `;

  const params = {
    query: query,
    limit: parseInt(limit),
    offset: parseInt(offset)
  };

  db.query(querySql, params, (err, results) => {
    if (err) {
      console.error('Error executing query:', err);
      res.status(500).send({ error: 'Database error' });
    } else {
      res.json(results);
    }
  });
});

const port = 3000;
app.listen(port, () => {
  console.log(`Server listening on port ${port}`);
});
// package.json
{
  "name": "your-app",
  "version": "1.0.0",
  "scripts": {
    "start": "node app.js"
  },
  "dependencies": {
    "express": "^4.17.3",
    "mysql": "^2.18.1"
  }
}
