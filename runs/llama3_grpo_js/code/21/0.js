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
    const username = req.params.username;
    const todoId = req.params.todo_id;

    // Query the database for the todo
    db.query('SELECT * FROM todos WHERE username =? AND id =?', [username, todoId], (err, results) => {
        if (err) {
            console.error(err);
            res.status(404).send('Todo not found');
        } else if (results.length === 0) {
            res.status(404).send('Todo not found');
        } else {
            const todo = results[0];
            // Return the description as a HTML String
            const description = todo.description;
            const html = `Description: ${description}`;
            res.send(html);
        }
    });
});
