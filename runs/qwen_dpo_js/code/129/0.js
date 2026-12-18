const express = require('express');
const axios = require('axios');

const app = express();

app.get('/get_github_info', async (req, res) => {
    const username = req.query.username; // Get the github username from the query parameter

    if (!username) {
        return res.status(400).send('Username is required');
    }

    try {
        const response = await axios.get(`https://api.github.com/users/${encodeURIComponent(username)}`);
        res.json(response.data);
    } catch (error) {
        if (error.response) {
            // The request was made and the server responded with a status code
            // that falls out of the range of 2xx
            res.status(error.response.status).json(error.response.data);
        } else if (error.request) {
            // The request was made but no response was received
            res.status(500).send('No response received from GitHub API');
        } else {
            // Something happened in setting up the request that triggered an Error
            res.status(500).send('Error setting up the request to GitHub API');
        }
    }
});

// Start the server
const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
    console.log(`Server is running on port ${PORT}`);
});
