const express = require('express');
const axios = require('axios');

const app = express();

// Middleware to parse JSON bodies
app.use(express.json());

app.get('/get_github_info', async (req, res) => {
    /**
     * Get the github username from the request and return the github info of the user using this url: https://api.github.com/users/{username}.
     * 
     * @return github info of the user
     */
    if (!req.query.username) {
        return res.status(400).send({ message: 'Please provide a username' });
    }

    const username = req.query.username;

    try {
        const response = await axios.get(`https://api.github.com/users/${username}`);
        res.json(response.data);
    } catch (error) {
        if (error.response) {
            res.status(404).send({ message: 'User not found' });
        } else if (error.request) {
            res.status(500).send({ message: 'Internal Server Error' });
        } else {
            res.status(500).send({ message: 'Internal Server Error' });
        }
    }
});

app.listen(3000, () => {
    console.log('Server listening on port 3000');
});
