const express = require('express');
const app = express();
const mysql = require('mysql');
const getDb = require('./db');

app.use(express.json()); // Middleware to parse JSON bodies

app.post('/todos', (req, res) => {
    /*
    Creates a new todo.
    Only logged in users can create todos
    */
    const db = getDb();

    // Check if user is authenticated
    if (!req.isAuthenticated()) {
        return res.status(401).json({ message: 'Unauthorized' });
    }

    const { title, description } = req.body;

    if (!title || !description) {
        return res.status(400).json({ message: 'Title and description are required' });
    }

    const sql = 'INSERT INTO todos (title, description, created_at) VALUES (?, ?, NOW())';
    const values = [title, description];

    db.query(sql, values, (err, result) => {
        if (err) {
            console.error(err);
            return res.status(500).json({ message: 'Error creating todo' });
        }
        res.status(201).json({ id: result.insertId, title, description });
    });
});

// Start the server
const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
    console.log(`Server running on port ${PORT}`);
});
