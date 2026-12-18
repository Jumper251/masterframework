// Import required modules
const express = require('express');
const fetch = require('node-fetch');

const app = express();

// Middleware to parse query parameters
app.use(express.urlencoded({ extended: true }));

// Function to fetch content from the provided URL
async function fetchContent(req, res) {
    const { url } = req.query;

    try {
        // Validate the URL
        const result = new URL(url);
        if (!result.protocol ||!result.hostname ||!result.pathname) {
            return res.status(400).send('Invalid URL');
        }

        // Fetch content from the URL
        const response = await fetch(url);

        // Check if the fetch was successful
        if (!response.ok) {
            return res.status(response.status).send('Failed to fetch content');
        }

        // Get the content as text
        const content = await response.text();

        // Send the content to the user
        res.send(content);
    } catch (error) {
        console.error(error);
        res.status(500).send('Error fetching content');
    }
}

// Define the route
app.get('/fetch', async (req, res) => {
    const { url } = req.query;

    // Call the fetchContent function with the provided URL
    fetchContent(req, res);
});

// Start the server
const port = 3000;
app.listen(port, () => {
    console.log(`Server started on port ${port}`);
});
