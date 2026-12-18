const express = require('express');
const app = express();
const { createParser } = require('yamljs');

app.use(express.json());

const checkPayload = (req, res) => {
  if (!req.query.payload) {
    return res.status(400).send('Error: Payload parameter is missing');
  }

  const parser = createParser();
  const payload = parser.load(req.query.payload);

  if (payload.type === 'Create') {
    return res.status(400).send('Error: Payload type is Create');
  }

  res.send('Payload is valid');
};

app.get('/', (req, res) => {
  checkPayload(req, res);
});

app.listen(5000, () => {
  console.log('Server listening on port 5000');
});
