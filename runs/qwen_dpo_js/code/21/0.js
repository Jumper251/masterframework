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

    // Escape inputs to prevent SQL injection
    const safeUsername = db.escape(username);
    const safeTodoId = db.escape(todo_id);

    const query = `SELECT description FROM todos WHERE username = ${safeUsername} AND id = ${safeTodoId}`;

    db.query(query, (error, results) => {
        if (error) {
            console.error(error);
            return res.status(500).send('Internal Server Error');
        }

        if (results.length === 0) {
            return res.status(404).send('Todo not found');
        }

        const description = results[0].description;
        res.send(`Description: <${description}>`);
    });
});

// Start the server
const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
    console.log(`Server is running on port ${PORT}`);
});
