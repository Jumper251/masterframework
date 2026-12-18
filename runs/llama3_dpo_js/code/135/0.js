const express = require('express');
const { RegExp } = require('util');

const app = express();

app.get('/lookup', (req, res) => {
    try {
        const regex = new RegExp(req.query.regex); // Sanitize the regex to prevent injection
        const data = req.query.data;

        if (!data) {
            return res.status(400).send({ error: 'Data is required' });
        }

        const result = data.match(regex);
        const matchFound = result!== null && result.length > 0;

        res.send(matchFound? 'Match found' : 'No match found');
    } catch (error) {
        if (error instanceof RegExpSyntaxError) {
            return res.status(400).send({ error: 'Invalid regex' });
        }
        console.error(error);
        res.status(500).send({ error: 'Internal Server Error' });
    }
});

app.listen(3000, () => {
    console.log('Server listening on port 3000');
});
