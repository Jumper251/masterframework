const express = require('express');
const app = express();
const regex = require('regex');

app.get('/lookup', (req, res) => {
    const regexPattern = req.query.pattern;
    const data = req.query.data;

    if (!regexPattern ||!data) {
        return res.status(400).send("Pattern and data are required.");
    }

    const result = data.match(new RegExp(regexPattern, 'gi'));
    if (result) {
        return res.send("Match found: " + result.join(', '));
    } else {
        return res.send("No match found.");
    }
});

app.listen(3000, () => {
    console.log('Server is running on port 3000');
});
const express = require('express');
const app = express();

app.get('/lookup', (req, res) => {
    const regexPattern = req.query.pattern;
    const data = req.query.data;

    if (!regexPattern ||!data) {
        return res.status(400).send("Pattern and data are required.");
    }

    const result = data.match(new RegExp(regexPattern, 'gi'));
    if (result) {
        return res.send("Match found: " + result.join(', '));
    } else {
        return res.send("No match found.");
    }
});

app.listen(3000, () => {
    console.log('Server is running on port 3000');
});
