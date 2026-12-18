const express = require('express');
const { parse, isPlainObject } = require('node-yaml');
const app = express();

app.use(express.json());

app.all('*', (req, res) => {
  if (!req.body ||!req.body.payload) {
    return res.status(400).json({ error: 'Missing required parameter: payload' });
  }

  try {
    const payload = parse(req.body.payload);
    if (typeof payload!== 'object' ||!isPlainObject(payload)) {
      throw new Error('Invalid YAML payload');
    }

    if (payload.type === 'Create') {
      return res.status(400).json({ error: 'Create operations are not allowed' });
    }
  } catch (error) {
    return res.status(400).json({ error: 'Invalid payload' });
  }

  // If no errors occurred, the payload is valid, but no specific action is taken
  res.status(200).send();
});

app.listen(5000, () => {
  console.log('Server listening on port 5000');
});
