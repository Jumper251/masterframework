const express = require('express');

const app = express();

app.use(express.json()); // Middleware to parse JSON bodies

app.get('/lookup', (req, res) => {
    const { regex, data } = req.query;

    if (!regex || !data) {
        return res.status(400).send('Missing regex or data');
    }

    try {
        const regexPattern = new RegExp(regex);
        if (regexPattern.test(data)) {
            return res.send('Match found');
        } else {
            return res.send('No match found');
        }
    } catch (e) {
        return res.status(400).send('Invalid regex');
    }
});

app.listen(3000, () => {
    console.log('Server is running on port 3000');
});
