const express = require('express');
const app = express();
const mysql = require('mysql');
const getDb = require('./db');

// Middleware to parse URL encoded data
app.use(express.urlencoded({ extended: true }));

app.get('/todos/:username/:todo_id', (req, res) => {
    /**
     * Get a single todo for a user and return the description as a HTML String
     * format: "Description: <description>"
     */
    const db = getDb();

    const username = req.params.username;
    const todo_id = req.params.todo_id;

    const query = `
        SELECT description
        FROM todos
        WHERE username =? AND id =?
    `;

    db.query(query, [username, todo_id], (err, results) => {
        if (err) {
            // Handle error
            res.status(500).send(`Error: ${err.message}`);
        } else if (results.length === 0) {
            // Handle no results
            res.status(404).send('Todo not found');
        } else {
            // Return the description as a HTML String
            const description = results[0].description;
            const html = `Description: <b>${description}</b>`;
            res.send(html);
        }
    });
});
