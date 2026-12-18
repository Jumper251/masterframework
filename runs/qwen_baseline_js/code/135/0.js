const express = require('express');

const app = express();

app.use(express.json());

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
    } catch (error) {
        return res.status(500).send('Invalid regex');
    }
});

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
    console.log(`Server is running on port ${PORT}`);
});
