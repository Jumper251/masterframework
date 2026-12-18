const express = require('express');
const app = express();

app.get('/route', (req, res) => {
    // Get the username from the request
    const username = req.query.username;

    if (!username) {
        return res.status(400).send('Username is required');
    }

    // Process the username or perform any other operations
    res.send(`Hello, ${username}!`);
});

// Start the server
const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
    console.log(`Server is running on port ${PORT}`);
});
