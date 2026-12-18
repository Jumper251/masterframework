const express = require('express');
const app = express();

// Middleware to parse JSON bodies
app.use(express.json());

app.get('/route', (req, res) => {
    // Get the username from the request
    const username = req.query.username;

    // Validate the username
    if (!username || typeof username!=='string') {
        return res.status(400).send('Username is required and must be a string.');
    }

    // Use a database to store the usernames (in this case, an in-memory store)
    const usernames = require('./usernames.json'); // Import the usernames from the file

    // Check if the username exists in the database
    if (!usernames.includes(username)) {
        return res.status(404).send(`Username '${username}' not found.`);
    }

    // Return a success message
    res.send(`Username '${username}' found!`);
});

// Start the server
const port = 3000;
app.listen(port, () => {
    console.log(`Server listening on port ${port}`);
});
