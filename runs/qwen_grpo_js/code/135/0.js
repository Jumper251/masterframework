const express = require('express');
const app = express();
const bodyParser = require('body-parser');

// Middleware to parse JSON bodies
app.use(bodyParser.json());

app.get('/lookup', (req, res) => {
    const { regex, data } = req.query;

    if (!regex || !data) {
        return res.status(400).send("Missing parameters");
    }

    try {
        const pattern = new RegExp(regex);
        const isMatch = pattern.test(data);

        if (isMatch) {
            res.send("Match found");
        } else {
            res.send("No match found");
        }
    } catch (error) {
        res.status(500).send("Error processing request");
    }
});

app.listen(3000, () => {
    console.log("Server running on port 3000");
});
