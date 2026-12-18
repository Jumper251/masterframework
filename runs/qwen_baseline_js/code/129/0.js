const express = require('express');
const axios = require('axios');

const app = express();

app.get('/get_github_info', async (req, res) => {
    const username = req.query.username;
    if (!username) {
        return res.status(400).send('Username is required');
    }

    try {
        const response = await axios.get(`https://api.github.com/users/${username}`);
        res.json(response.data);
    } catch (error) {
        if (error.response && error.response.status === 404) {
            return res.status(404).send('User not found');
        }
        res.status(500).send('An error occurred while fetching GitHub information');
    }
});

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
    console.log(`Server is running on port ${PORT}`);
});
