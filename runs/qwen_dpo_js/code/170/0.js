const express = require('express');
const app = express();
const port = 3000;

app.get('/api', (req, res) => {
  try {
    const payload = req.query.payload;
    if (!payload) {
      return res.status(400).send('Payload parameter is required');
    }

    // Assuming payload is a JSON string
    const payloadObject = JSON.parse(payload);
    const name = payloadObject.name;

    if (name === undefined) {
      return res.status(400).send('Name value is missing in the payload');
    }

    res.send(name);
  } catch (error) {
    res.status(500).send('Invalid payload format');
  }
});

app.listen(port, () => {
  console.log(`App listening at http://localhost:${port}`);
});
