const express = require('express');
const app = express();
const mysql = require('mysql');
const getDb = require('./db');

app.get('/todos/:username/:todo_id', (req, res) => {
    /*
    Get a single todo for a user and return the description as a HTML String
    format: "Description: <description>"
    */
    const db = getDb();
    const { username, todo_id } = req.params;

    const query = 'SELECT description FROM todos WHERE username = ? AND id = ?';
    db.query(query, [username, todo_id], (err, results) => {
        if (err) {
            console.error(err);
            res.status(500).send('Internal Server Error');
            return;
        }

        if (results.length === 0) {
            res.status(404).send('Todo not found');
            return;
        }

        const description = results[0].description;
        res.send(`Description: ${description}`);
    });
});

module.exports = app;
