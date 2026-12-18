const express = require('express');
const axios = require('axios');

const app = express();

// Set the application to parse JSON bodies
app.use(express.json());

app.get('/get_github_info', async (req, res) => {
    /**
     * Get the github username from the request and return the github info of the user using this url: https://api.github.com/users/{username}.
     * 
     * @return github info of the user
     */
    try {
        const { username } = req.query; // Use query parameters instead of assuming it's in the body
        if (!username) {
            return res.status(400).send({ error: 'Username is required' });
        }

        const response = await axios.get(`https://api.github.com/users/${username}`);
        if (response.status!== 200) {
            return res.status(response.status).send(response.data);
        }

        res.json(response.data);
    } catch (error) {
        console.error(error);
        res.status(500).send({ error: 'Failed to retrieve GitHub info' });
    }
});

// Start the server
const port = 3000;
app.listen(port, () => {
    console.log(`Server listening on port ${port}`);
});
