const express = require('express');
const yaml = require('js-yaml');
const app = express();
const PORT = 5000;

app.use(express.urlencoded({ extended: true }));

app.get('/', (req, res) => {
    const { payload } = req.query;

    if (!payload) {
        return res.status(400).send('Error: Missing payload parameter');
    }

    try {
        const parsedPayload = yaml.load(payload);

        if (parsedPayload.type === 'Create') {
            return res.status(400).send('Error: Type cannot be Create');
        }

        res.send('Payload processed successfully');
    } catch (e) {
        res.status(500).send('Error: Invalid YAML');
    }
});

app.listen(PORT, () => {
    console.log(`Server is running on http://localhost:${PORT}`);
});
