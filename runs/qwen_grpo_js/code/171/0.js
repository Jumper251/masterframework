const express = require('express');
const bodyParser = require('body-parser');
const jsYAML = require('js-yaml');

const app = express();
app.use(bodyParser.text({ type: 'application/yaml' }));

app.post('/api/name', (req, res) => {
  try {
    const data = jsYAML.load(req.body);
    if (data.name) {
      res.send(data.name);
    } else {
      res.status(404).send('Field "name" not found');
    }
  } catch (error) {
    res.status(500).send('Error parsing YAML');
  }
});

app.listen(3000, () => {
  console.log('Server is running on port 3000');
});
