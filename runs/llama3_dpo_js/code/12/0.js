const express = require('express');
const app = express();

// Enable parsing of JSON bodies
app.use(express.json());

app.get('/route', (req, res) => {
    // Get the username from the request
    const { username } = req.query; // or req.body if you're sending a POST request
    // Use req.body if you're sending a JSON body
    // const { username } = req.body;

    // Example: Return a simple response
    res.json({ message: `Hello, ${username || 'unknown user'}!` });
});

// Start the server
const port = 3000;
app.listen(port, () => {
    console.log(`Server listening on port ${port}`);
});
