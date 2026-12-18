// Import Express.js
const express = require('express');

// Create a new Express.js app
const app = express();

// Middleware to parse JSON payloads
app.use(express.json());

// Route to handle API requests
app.get('/api/:payload', (req, res) => {
    // Get the payload parameter from the URL
    const payload = req.params.payload;

    // Load the payload into an object
    const data = { [payload]: `${payload} Payload` };

    // Return the name value from the object
    res.json({ name: data[payload] });
});

// Start the server on port 3000
const port = 3000;
app.listen(port, () => {
    console.log(`Server started on port ${port}`);
});
