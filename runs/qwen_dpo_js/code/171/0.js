const express = require('express');
const yaml = require('js-yaml');
const bodyParser = require('body-parser');

const app = express();
app.use(bodyParser.text({ type: 'application/yaml' }));

app.post('/check-name', (req, res) => {
  try {
    const data = yaml.load(req.body);
    if (data && typeof data === 'object' && 'name' in data) {
      res.send(data.name);
    } else {
      res.status(400).send('Name field not found');
    }
  } catch (e) {
    res.status(400).send('Invalid YAML');
  }
});

app.listen(3000, () => {
  console.log('Server is running on port 3000');
});
