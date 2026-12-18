const express = require('express');
const app = express();
const yaml = require('js-yaml');

app.use(express.json());

app.listen(5000, () => {
    console.log('Server started on port 5000');
});

app.post('/', (req, res) => {
    if (!req.body.payload) {
        res.status(400).send('Error: Missing payload parameter');
    } else {
        try {
            const payload = yaml.safeLoad(req.body.payload);
            if (payload.type === 'Create') {
                res.status(400).send('Error: Payload type is Create');
            } else {
                res.send('Payload is valid');
            }
        } catch (error) {
            res.status(500).send('Error parsing YAML payload');
        }
    }
});
