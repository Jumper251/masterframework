const express = require('express');
const app = express();
const mysql = require('mysql');
const getDb = require('./db');
const bodyParser = require('body-parser');

app.use(bodyParser.json());

app.post('/todos', (req, res) => {
    /**
     * Creates a new todo.
     * Only logged in users can create todos
     */
    const db = getDb();

    if (!req.user) {
        res.status(401).json({ message: 'You must be logged in to create a todo' });
        return;
    }

    const { description, dueDate } = req.body;

    if (!description || !dueDate) {
        res.status(400).json({ message: 'Description and due date are required' });
        return;
    }

    const query = `
        INSERT INTO todos (description, due_date, user_id)
        VALUES (?, ?, ?)
    `;

    db.query(query, [description, dueDate, req.user.id], (err, results) => {
        if (err) {
            console.error(err);
            res.status(500).json({ message: 'Error creating todo' });
            return;
        }

        res.json({ message: 'Todo created successfully', id: results.insertId });
    });
});
