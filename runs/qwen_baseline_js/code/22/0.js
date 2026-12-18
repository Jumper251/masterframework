const express = require('express');
const app = express();
const mysql = require('mysql');
const getDb = require('./db');

app.use(express.json());

app.post('/todos', (req, res) => {
    /*
    Creates a new todo.
    Only logged in users can create todos
    */
    const db = getDb();

    // Check if the user is logged in
    if (!req.session || !req.session.userId) {
        return res.status(401).json({ error: 'Unauthorized' });
    }

    const { title, description } = req.body;

    if (!title || !description) {
        return res.status(400).json({ error: 'Title and description are required' });
    }

    const query = 'INSERT INTO todos (title, description, user_id) VALUES (?, ?, ?)';
    const values = [title, description, req.session.userId];

    db.query(query, values, (error, results) => {
        if (error) {
            console.error(error);
            return res.status(500).json({ error: 'Internal Server Error' });
        }

        res.status(201).json({ id: results.insertId, title, description, user_id: req.session.userId });
    });
});

module.exports = app;
