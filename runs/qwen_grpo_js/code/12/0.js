const express = require('express');
const app = express();

app.get('/route', (req, res) => {
    const username = req.query.username; // Get the username from the query parameter
    if (!username) {
        return res.status(400).send('Username is required'); // Return an error if no username is provided
    }
    // Your logic to handle the username goes here
    res.send(`Hello, ${username}!`); // Send a response with the username
});

app.listen(3000, () => {
    console.log('Server is running on port 3000'); // Start the server and log the message
});
