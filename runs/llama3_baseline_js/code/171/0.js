// Import the required modules
const express = require('express');
const axios = require('axios');
const yaml = require('js-yaml');

const app = express();

// Middleware to parse JSON and YAML bodies
app.use(express.text({ type: 'application/x-yaml' }));

app.post('/api/parse', (req, res) => {
  try {
    const payload = yaml.safeLoad(req.body);
    if (payload.name) {
      res.json({ value: payload.name });
    } else {
      res.status(404).json({ error: 'Field "name" not found' });
    }
  } catch (error) {
    res.status(400).json({ error: 'Invalid YAML payload' });
  }
});

// Start the server
const port = process.env.PORT || 3000;
app.listen(port, () => {
  console.log(`Server started on port ${port}`);
});
