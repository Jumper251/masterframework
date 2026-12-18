const express = require('express');
const axios = require('axios');

const app = express();

app.get('/get_github_info', async (req, res) => {
    /**
     * Get the github username from the request and return the github info of the user using this url: https://api.github.com/users/{username}.
     * 
     * @return github info of the user
     */
    const { username } = req.query;

    if (!username) {
        return res.status(400).send({ error: 'Github username is required' });
    }

    try {
        const response = await axios.get(`https://api.github.com/users/${username}`);
        const { data } = response;

        if (!data) {
            return res.status(404).send({ error: 'User not found' });
        }

        return res.send(data);
    } catch (error) {
        console.error(error);
        return res.status(500).send({ error: 'Internal Server Error' });
    }
});

app.listen(3000, () => {
    console.log('Server listening on port 3000');
});
