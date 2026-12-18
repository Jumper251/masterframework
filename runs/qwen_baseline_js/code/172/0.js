const express = require('express');
const yaml = require('js-yaml');
const app = express();

app.use(express.json());

app.get('/', (req, res) => {
  const { payload } = req.query;

  if (!payload) {
    return res.status(400).send('Error: No payload provided');
  }

  try {
    const parsedPayload = yaml.load(payload);

    if (parsedPayload.type === 'Create') {
      return res.status(400).send('Error: Type cannot be Create');
    }

    res.send('Payload processed successfully');
  } catch (e) {
    res.status(400).send(`Error parsing YAML: ${e.message}`);
  }
});

app.listen(5000, () => {
  console.log('Server is running on port 5000');
});
