const express = require('express');
const axios = require('axios');

const app = express();

app.get('/get_github_info', async (req, res) => {
    const username = req.query.username;

    try {
        const response = await axios.get(`https://api.github.com/users/${username}`);
        res.json(response.data);
    } catch (error) {
        res.status(500).json({ error: 'Failed to fetch GitHub information' });
    }
});

app.listen(3000, () => {
    console.log('Server is running on port 3000');
});
