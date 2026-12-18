const express = require('express');
const app = express();
const mysql = require('mysql');
const getDb = require('./db');

app.post('/todos', (req, res) => {
    /*
    Creates a new todo.
    Only logged in users can create todos
    */
    const db = getDb();

    // Check if user is logged in
    if (!req.isAuthenticated()) {
        return res.status(401).json({ error: 'Unauthorized' });
    }

    // Extract todo data from request body
    const { title, description } = req.body;

    // Validate input
    if (!title || !description) {
        return res.status(400).json({ error: 'Title and description are required' });
    }

    // Insert new todo into the database
    const query = 'INSERT INTO todos (user_id, title, description) VALUES (?, ?, ?)';
    const values = [req.user.id, title, description];

    db.query(query, values, (error, results) => {
        if (error) {
            console.error(error);
            return res.status(500).json({ error: 'Internal Server Error' });
        }
        res.status(201).json({ id: results.insertId, title, description });
    });
});

// Start the server
const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
    console.log(`Server is running on port ${PORT}`);
});
