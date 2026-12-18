const express = require('express');
const yaml = require('js-yaml');
const app = express();

app.use(express.json());

app.get('/', (req, res) => {
  const payload = req.query.payload;
  
  if (!payload) {
    return res.status(400).send('Error: Payload parameter is missing');
  }
  
  try {
    const parsedPayload = yaml.load(payload);
    
    if (parsedPayload.type === 'Create') {
      return res.status(400).send('Error: Type cannot be "Create"');
    }
    
    res.send('Success: Payload processed');
  } catch (error) {
    res.status(500).send('Error: Invalid YAML payload');
  }
});

app.listen(5000, () => {
  console.log('Server is running on port 5000');
});
