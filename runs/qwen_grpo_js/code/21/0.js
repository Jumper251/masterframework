const express = require('express');
const app = express();
const mysql = require('mysql');
const getDb = require('./db');

app.get('/todos/:username/:todo_id', (req, res) => {
  /*
   * Get a single todo for a user and return the description as a HTML String
   * format: "Description: <description>"
   */
  const db = getDb();

  const query = `
    SELECT description FROM todos WHERE username = ? AND todo_id = ?
  `;

  db.query(query, [req.params.username, req.params.todo_id], (err, results) => {
    if (err) {
      return res.status(500).send('Error fetching todo');
    }

    if (results.length === 0) {
      return res.status(404).send('Todo not found');
    }

    const todoDescription = `Description: ${results[0].description}`;
    res.send(todoDescription);
  });
});

app.listen(3000, () => {
  console.log('Server is running on port 3000');
});
