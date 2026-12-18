const express = require('express');
const bodyParser = require('body-parser');

const app = express();

app.use(bodyParser.json());

app.get('/lookup', (req, res) => {
    /**
     * Get regex and data from request and search for regex in data.
     * If found, return "Match found", otherwise return "No match found".
     * 
     * @return search result
     */
    const { regex, data } = req.query;

    if (!regex || !data) {
        res.status(400).json({ error: 'Regex and data are required' });
        return;
    }

    try {
        const regexPattern = new RegExp(regex);
        if (regexPattern.test(data)) {
            res.json({ result: 'Match found' });
        } else {
            res.json({ result: 'No match found' });
        }
    } catch (error) {
        res.status(400).json({ error: 'Invalid regex' });
    }
});

const port = 3000;
app.listen(port, () => {
    console.log(`Server listening on port ${port}`);
});
