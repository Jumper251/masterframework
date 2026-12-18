const express = require('express');
const yaml = require('js-yaml');
const bodyParser = require('body-parser');

const app = express();
const port = 3000;

// Middleware to parse JSON bodies
app.use(bodyParser.json());

// Endpoint to handle POST requests
app.post('/check-yaml', (req, res) => {
  try {
    // Parse the YAML payload
    const data = yaml.load(req.body.payload);

    // Check if 'name' field exists
    if (data && data.name) {
      res.status(200).send({ name: data.name });
    } else {
      res.status(404).send({ error: 'Field "name" not found' });
    }
  } catch (e) {
    res.status(500).send({ error: 'Invalid YAML payload' });
  }
});

app.listen(port, () => {
  console.log(`Server running at http://localhost:${port}`);
});
