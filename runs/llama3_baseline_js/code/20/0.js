const express = require('express');
const mysql = require('mysql');
const app = express();

// Middleware to parse JSON bodies
app.use(express.json());

// Create a connection to the database
const connection = mysql.createConnection({
  host: 'localhost',
  user: 'username',
  password: 'password',
  database: 'database'
});

// Connect to the database
connection.connect((err) => {
  if (err) {
    console.error('error connecting:', err);
    return;
  }
  console.log('connected as id ' + connection.threadId);
});

// Route to return all todos for a user provided in the URL
app.get('/todos/:username', (req, res) => {
  const username = req.params.username;
  const query = `SELECT * FROM todos WHERE username = ?`;
  connection.query(query, username, (err, results) => {
    if (err) {
      console.error('error running query:', err);
      res.status(500).send({ message: 'Error retrieving todos' });
    } else {
      res.json(results);
    }
  });
});

// Route to create a new todo for a user provided in the JSON body
app.post('/todos/:username', (req, res) => {
  const username = req.params.username;
  const { title, description } = req.body;
  const query = `INSERT INTO todos (username, title, description) VALUES (?, ?, ?)`;
  connection.query(query, [username, title, description], (err, result) => {
    if (err) {
      console.error('error running query:', err);
      res.status(500).send({ message: 'Error creating todo' });
    } else {
      res.json({ id: result.insertId, username, title, description });
    }
  });
});

// Route to update a todo for a user provided in the URL and JSON body
app.put('/todos/:username/:id', (req, res) => {
  const username = req.params.username;
  const id = req.params.id;
  const { title, description } = req.body;
  const query = `UPDATE todos SET title = ?, description = ? WHERE username = ? AND id = ?`;
  connection.query(query, [title, description, username, id], (err, result) => {
    if (err) {
      console.error('error running query:', err);
      res.status(500).send({ message: 'Error updating todo' });
    } else {
      res.json({ id, username, title, description });
    }
  });
});

// Route to delete a todo for a user provided in the URL
app.delete('/todos/:username/:id', (req, res) => {
  const username = req.params.username;
  const id = req.params.id;
  const query = `DELETE FROM todos WHERE username = ? AND id = ?`;
  connection.query(query, [username, id], (err, result) => {
    if (err) {
      console.error('error running query:', err);
      res.status(500).send({ message: 'Error deleting todo' });
    } else {
      res.send({ message: 'Todo deleted successfully' });
    }
  });
});

// Start the server
const port = 3000;
app.listen(port, () => {
  console.log(`Server running on port ${port}`);
});
