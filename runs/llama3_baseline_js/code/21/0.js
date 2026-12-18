// Import required modules
const express = require('express');
const app = express();
const mysql = require('mysql');
const getDb = require('./db');

// Configure Express to parse JSON bodies
app.use(express.json());
app.use(express.urlencoded({ extended: true }));

// Function to get a single todo for a user and return the description as a HTML String
app.get('/todos/:username/:todo_id', (req, res) => {
    const db = getDb();
    
    const username = req.params.username;
    const todoId = req.params.todo_id;
    
    // SQL query to retrieve a single todo
    const query = "SELECT description FROM todos WHERE username = ? AND id = ?";
    
    // Execute the query
    db.query(query, [username, todoId], (err, results) => {
        if (err) {
            // Handle database error
            console.error(err);
            res.status(500).send('Error fetching todo');
        } else if (results.length === 0) {
            // Handle case where no matching todo is found
            res.status(404).send('No todo found for this user');
        } else {
            // Get the description of the first matching todo (assuming one-to-one match)
            const description = results[0].description;
            
            // Return the description as a HTML String
            res.set("Content-Type", "text/html");
            res.send(`Description: ${description}`);
        }
    });
});

// Start the Express server
const PORT = 3000;
app.listen(PORT, () => {
    console.log(`Server listening on port ${PORT}`);
});
